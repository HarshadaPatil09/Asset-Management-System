from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.schemas.tickets import TicketCreate, TicketUpdate, TicketResponse
from src.services.tickets import create_ticket, update_ticket, get_tickets_by_user, get_all_tickets, get_tickets_by_status
from src.auth.dependencies import get_current_user
from src.models.tickets import TicketStatus
from typing import List

router = APIRouter(tags=["Tickets"])


@router.post("/create-ticket", response_model=TicketResponse)
def create_new_ticket(ticket_data: TicketCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return create_ticket(db, ticket_data, current_user)


@router.get("/my-tickets", response_model=List[TicketResponse])
def get_my_tickets(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return get_tickets_by_user(db, current_user.id)


@router.get("/status/{status}", response_model=List[TicketResponse])
def get_tickets_by_status_route(status: TicketStatus, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return get_tickets_by_status(db, status, current_user.role.name, db)


@router.put("/update-ticket", response_model=TicketResponse)
def update_ticket_route(ticket_id: str, ticket_data: TicketUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return update_ticket(db, ticket_id, ticket_data, current_user)


@router.get("/all", response_model=List[TicketResponse])
def get_all_tickets_route(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    if current_user.role.name not in ["Superadmin", "Workspace Owner", "IT Admin"]:
        raise HTTPException(status_code=403, detail="Not authorized")
    return get_all_tickets(db)
