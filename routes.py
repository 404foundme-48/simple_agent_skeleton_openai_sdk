from fastapi import APIRouter, Query
from typing import Optional
from models import UserCreate, TicketCreate, TicketCommentCreate
import services

router = APIRouter()

@router.post("/users")
def api_create_user(payload: UserCreate):
    return services.create_user(payload)

@router.get("/users")
def api_list_users():
    return services.list_users()

@router.post("/tickets")
def api_create_ticket(payload: TicketCreate):
    return services.create_ticket(payload)

@router.get("/tickets")
def api_list_tickets(status: Optional[str] = Query(default=None, enum=["open","pending","closed"])):
    return services.list_tickets(status=status)

@router.post("/comments")
def api_create_comment(payload: TicketCommentCreate):
    return services.create_comment(payload)

@router.get("/comments")
def api_list_comments(ticket_id: Optional[str] = None):
    return services.list_comments(ticket_id=ticket_id)

@router.get("/analytics/count-users")
def api_count_users():
    return services.count_users()

@router.get("/analytics/open-tickets-by-user")
def api_open_tickets_by_user(limit: int = 10):
    return services.open_tickets_by_user(limit=limit)

@router.get("/analytics/avg-resolution-hours")
def api_avg_resolution_time(days: int = 7):
    return services.avg_resolution_time_hours(days=days)

@router.get("/analytics/top-users-by-ticket-count")
def api_top_users_by_ticket_count(limit: int = 3):
    return services.top_users_by_ticket_count(limit=limit)
