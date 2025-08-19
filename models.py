from __future__ import annotations
from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship
import uuid

class UserBase(SQLModel):
    email: str
    full_name: str
    created_at: Optional[datetime] = None

class User(UserBase, table=True):
    __tablename__ = "users"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

class UserCreate(UserBase):
    pass

class UserRead(UserBase):
    id: uuid.UUID

class TicketBase(SQLModel):
    user_id: uuid.UUID = Field(foreign_key="users.id")
    status: str
    subject: str
    created_at: Optional[datetime] = None
    closed_at: Optional[datetime] = None

class Ticket(TicketBase, table=True):
    __tablename__ = "tickets"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

class TicketCreate(SQLModel):
    user_id: uuid.UUID
    status: str
    subject: str

class TicketRead(TicketBase):
    id: uuid.UUID

class TicketCommentBase(SQLModel):
    ticket_id: uuid.UUID = Field(foreign_key="tickets.id")
    author_user_id: uuid.UUID = Field(foreign_key="users.id")
    body: str
    created_at: Optional[datetime] = None

class TicketComment(TicketCommentBase, table=True):
    __tablename__ = "ticket_comments"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

class TicketCommentCreate(SQLModel):
    ticket_id: uuid.UUID
    author_user_id: uuid.UUID
    body: str

class TicketCommentRead(TicketCommentBase):
    id: uuid.UUID
