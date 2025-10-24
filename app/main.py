from fastapi import FastAPI
from app.db import init_db
from app.routers import tickets, ml
from contextlib import asynccontextmanager
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
app = FastAPI(title="AI Ticketing - FastAPI Starter", lifespan=lifespan)


    
app.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
app.include_router(ml.router, prefix="/ml", tags=["ml"])



