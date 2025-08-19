from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from sqlmodel import select, func
from database import get_session
from models import User, UserCreate, Ticket, TicketCreate, TicketComment, TicketCommentCreate

def create_user(payload: UserCreate) -> Dict[str, Any]:
    with get_session() as s:
        user = User(email=payload.email, full_name=payload.full_name)
        s.add(user); s.commit(); s.refresh(user)
        return {"id": str(user.id), "email": user.email, "full_name": user.full_name}

def list_users() -> List[Dict[str, Any]]:
    with get_session() as s:
        rows = s.exec(select(User).order_by(User.created_at.desc())).all()
        return [{"id": str(r.id), "email": r.email, "full_name": r.full_name} for r in rows]

def create_ticket(payload: TicketCreate) -> Dict[str, Any]:
    with get_session() as s:
        t = Ticket(user_id=payload.user_id, status=payload.status, subject=payload.subject)
        s.add(t); s.commit(); s.refresh(t)
        return {"id": str(t.id), "user_id": str(t.user_id), "status": t.status, "subject": t.subject}

def list_tickets(status: Optional[str] = None) -> List[Dict[str, Any]]:
    with get_session() as s:
        stmt = select(Ticket)
        if status:
            stmt = stmt.where(Ticket.status == status)
        stmt = stmt.order_by(Ticket.created_at.desc())
        rows = s.exec(stmt).all()
        return [{
            "id": str(r.id),
            "user_id": str(r.user_id),
            "status": r.status,
            "subject": r.subject,
            "created_at": r.created_at.isoformat() if r.created_at else None,
            "closed_at": r.closed_at.isoformat() if r.closed_at else None,
        } for r in rows]


def create_comment(payload: TicketCommentCreate) -> Dict[str, Any]:
    with get_session() as s:
        c = TicketComment(ticket_id=payload.ticket_id, author_user_id=payload.author_user_id, body=payload.body)
        s.add(c); s.commit(); s.refresh(c)
        return {"id": str(c.id), "ticket_id": str(c.ticket_id), "author_user_id": str(c.author_user_id), "body": c.body}

def list_comments(ticket_id: Optional[str] = None) -> List[Dict[str, Any]]:
    with get_session() as s:
        stmt = select(TicketComment)
        if ticket_id:
            from uuid import UUID
            stmt = stmt.where(TicketComment.ticket_id == UUID(ticket_id))
        stmt = stmt.order_by(TicketComment.created_at.desc())
        rows = s.exec(stmt).all()
        return [{
            "id": str(r.id), "ticket_id": str(r.ticket_id), "author_user_id": str(r.author_user_id),
            "body": r.body, "created_at": r.created_at.isoformat() if r.created_at else None
        } for r in rows]
def count_users() -> Dict[str, int]:
    with get_session() as s:
        total = s.exec(select(func.count()).select_from(User)).one()
        return {"total_users": int(total)}

def open_tickets_by_user(limit: int = 10) -> List[Dict[str, Any]]:
    """
    Equivalent to v_open_tickets_by_user, but computed in code so it's easy to read.
    """
    from models import User, Ticket
    with get_session() as s:
        stmt = (
            select(User.full_name, func.count(Ticket.id).label("open_count"))
            .join(Ticket, Ticket.user_id == User.id, isouter=True)
            .where((Ticket.status == "open") | (Ticket.id == None))  # include users with 0 open
            .group_by(User.id, User.full_name)
            .order_by(func.count(Ticket.id).desc())
            .limit(limit)
        )
        rows = s.exec(stmt).all()
        return [{"full_name": r[0], "open_ticket_count": int(r[1])} for r in rows]

def avg_resolution_time_hours(days: int = 7) -> Dict[str, Optional[float]]:
    """
    Average (closed_at - created_at) in hours for tickets closed in the last N days.
    """
    cutoff = datetime.utcnow() - timedelta(days=days)
    with get_session() as s:
        stmt = (
            select(func.avg(func.extract("epoch", Ticket.closed_at - Ticket.created_at)) / 3600.0)
            .where(Ticket.status == "closed")
            .where(Ticket.closed_at.is_not(None))
            .where(Ticket.closed_at >= cutoff)
        )
        avg_hours = s.exec(stmt).one()
        return {"window_days": days, "avg_resolution_hours": float(avg_hours) if avg_hours is not None else None}

def top_users_by_ticket_count(limit: int = 3) -> List[Dict[str, Any]]:
    with get_session() as s:
        stmt = (
            select(User.full_name, func.count(Ticket.id).label("cnt"))
            .join(Ticket, Ticket.user_id == User.id, isouter=True)
            .group_by(User.id, User.full_name)
            .order_by(func.count(Ticket.id).desc())
            .limit(limit)
        )
        rows = s.exec(stmt).all()
        return [{"full_name": r[0], "ticket_count": int(r[1])} for r in rows]
