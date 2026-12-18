
# Phase 2 - Task 10: Ticket Management API

from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.database.json_store import (
    add_record,
    get_records,
    update_record,
)

router = APIRouter(
    prefix="/tickets",
    tags=["IT Support Tickets"],
)


# --------------------------------------------------
# Request Models
# --------------------------------------------------

class TicketCreate(BaseModel):
    employee_id: str = Field(min_length=1)
    issue_description: str = Field(min_length=5, max_length=2000)
    category: str = "general"
    priority: Literal["low", "normal", "high", "critical"] = "normal"
    device_id: str | None = None


class TicketUpdate(BaseModel):
    status: Literal[
        "open",
        "in_progress",
        "pending",
        "resolved",
        "closed",
    ] | None = None

    assigned_to: str | None = None
    resolution_notes: str | None = None


# --------------------------------------------------
# Helper
# --------------------------------------------------

def current_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


# --------------------------------------------------
# 1. Create Ticket
# --------------------------------------------------

@router.post("/", status_code=201)
def create_ticket(request: TicketCreate):

    timestamp = current_timestamp()

    ticket = {
        "ticket_id": f"TKT-{uuid4().hex[:8].upper()}",
        "employee_id": request.employee_id,
        "issue_description": request.issue_description,
        "category": request.category,
        "priority": request.priority,
        "device_id": request.device_id,
        "status": "open",
        "assigned_to": None,
        "resolution_notes": None,
        "created_at": timestamp,
        "updated_at": timestamp,
    }

    add_record("tickets", ticket)

    return {
        "message": "Support ticket created successfully.",
        "ticket": ticket,
    }


# --------------------------------------------------
# 2. Get Employee Tickets
# --------------------------------------------------

@router.get("/")
def get_employee_tickets(
    employee_id: str = Query(min_length=1),
):

    tickets = get_records("tickets")

    employee_tickets = [
        ticket
        for ticket in tickets
        if ticket.get("employee_id") == employee_id
    ]

    return {
        "employee_id": employee_id,
        "total_tickets": len(employee_tickets),
        "tickets": employee_tickets,
    }


# --------------------------------------------------
# 3. Get Ticket by ID
# --------------------------------------------------

@router.get("/{ticket_id}")
def get_ticket(ticket_id: str):

    tickets = get_records("tickets")

    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            return ticket

    raise HTTPException(
        status_code=404,
        detail="Ticket not found.",
    )


# --------------------------------------------------
# 4. Update Ticket
# --------------------------------------------------

@router.patch("/{ticket_id}")
def update_ticket(
    ticket_id: str,
    request: TicketUpdate,
):

    updated_fields = request.model_dump(exclude_unset=True)

    if not updated_fields:
        raise HTTPException(
            status_code=400,
            detail="No update fields provided.",
        )

    updated_fields["updated_at"] = current_timestamp()

    updated_ticket = update_record(
        collection="tickets",
        record_id=ticket_id,
        updated_fields=updated_fields,
        id_field="ticket_id",
    )

    if updated_ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found.",
        )

    return {
        "message": "Ticket updated successfully.",
        "ticket": updated_ticket,
    }
