from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.db import get_session
from app.models import Ticket, TicketCreate, TicketRead
from app.crud import create_ticket, get_ticket, list_tickets, update_ticket
from app.ml.predict import predict_intent


router = APIRouter()


@router.post("/", response_model=TicketRead)
async def create_ticket_endpoint(ticket_in: TicketCreate, session: Session = Depends(get_session)):
    ticket = Ticket.model_validate(ticket_in)
    # persist first
    created = create_ticket(session, ticket)


    # call ML prediction
    try:
        res = predict_intent(created.text)
        created.intent = res.get("intent")
        created.confidence = res.get("confidence")
        update_ticket(session, created)
    except Exception as e:
        # ML failure should not break ticket creation
        print("ML error:", e)
    return created




@router.get("/", response_model=list[TicketRead])
async def list_tickets_endpoint(skip: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    return list_tickets(session, skip=skip, limit=limit)


@router.get("/{ticket_id}", response_model=TicketRead)
async def get_ticket_endpoint(ticket_id: int, session: Session = Depends(get_session)):
    t = get_ticket(session, ticket_id)
    if not t:
        raise HTTPException(status_code=404, detail="Ticket not found")
        return t