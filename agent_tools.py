from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

import services
from agents import Agent, FunctionTool, RunContextWrapper, function_tool


class EmptyArgs(BaseModel):
    pass

class ListTicketsArgs(BaseModel):
    status: Optional[str] = Field(
        default=None,
        description="Optional status filter: open | pending | closed",
    )


class ListCommentsArgs(BaseModel):
    ticket_id: Optional[str] = Field(
        default=None,
        description="Optional ticket UUID to filter comments by",
    )


class ToolResponse(BaseModel):
    success: bool = Field(default=True, description="Success status")
    error: Optional[str] = Field(default=None, description="Error message, if any")
    data: Optional[Dict[str, Any]] = Field(default=None, description="Returned data payload")


@function_tool
def list_users_tool(args: EmptyArgs) -> ToolResponse:
    try:
        users = services.list_users()
        return ToolResponse(data={"count": len(users), "users": users})
    except Exception as exc:
        return ToolResponse(success=False, error=str(exc))


@function_tool
def list_tickets_tool(args: ListTicketsArgs) -> ToolResponse:
    try:
        tickets = services.list_tickets(status=args.status)
        return ToolResponse(data={"count": len(tickets), "tickets": tickets})
    except Exception as exc:
        return ToolResponse(success=False, error=str(exc))


@function_tool
def list_comments_tool(args: ListCommentsArgs) -> ToolResponse:
    try:
        comments = services.list_comments(ticket_id=args.ticket_id)
        return ToolResponse(data={"count": len(comments), "comments": comments})
    except Exception as exc:
        return ToolResponse(success=False, error=str(exc))


