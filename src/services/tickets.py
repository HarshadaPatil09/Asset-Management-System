from sqlalchemy.orm import Session
from datetime import datetime
from src.models.tickets import Ticket, TicketStatus
from src.schemas.tickets import TicketCreate, TicketUpdate
from fastapi import HTTPException
from src.database.database import get_db


def create_ticket(db: Session, ticket_data: TicketCreate, current_user):
    ticket_dict = ticket_data.model_dump()
    ticket_dict.pop("requested_by_id", None)  

    new_ticket = Ticket(
        **ticket_dict,
        requested_by_id=current_user.id,
        created_by=current_user.email,
        status=TicketStatus.PENDING,
        created_at=datetime.utcnow(),
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket


def get_all_tickets(db: Session):
    return db.query(Ticket).all()


def get_tickets_by_user(db: Session, user_id: str):
    return db.query(Ticket).filter(Ticket.requested_by_id == user_id).all()


def get_tickets_by_status(db: Session, status: TicketStatus, db_user_role: str):
    if db_user_role in ["Superadmin", "Workspace Owner", "IT Admin"]:
        return db.query(Ticket).filter(Ticket.status == status).all()
    raise HTTPException(status_code=403, detail="Not authorized")


def update_ticket(db: Session, ticket_id: str, ticket_data: TicketUpdate, current_user):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    # Only admin-level roles can update tickets
    if current_user.role.name not in ["Superadmin", "Workspace Owner", "IT Admin"]:
        raise HTTPException(status_code=403, detail="You are not authorized to update tickets")

    for key, value in ticket_data.model_dump(exclude_unset=True).items():
        setattr(ticket, key, value)

    ticket.updated_by = current_user.email
    ticket.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(ticket)
    return ticket
