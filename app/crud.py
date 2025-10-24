from app.models import Ticket
from sqlmodel import Session


def create_ticket(session: Session, ticket_in: Ticket):
    session.add(ticket_in)
    session.commit()
    session.refresh(ticket_in)
    return ticket_in


def get_ticket(session: Session, ticket_id: int):
    return session.get(Ticket, ticket_id)


def list_tickets(session: Session, skip: int = 0, limit: int = 100):
    return session.query(Ticket).offset(skip).limit(limit).all()


def update_ticket(session: Session, ticket: Ticket):
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket