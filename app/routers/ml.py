from fastapi import APIRouter
from pydantic import BaseModel
from app.ml.predict import predict_intent


router = APIRouter()


class TextIn(BaseModel):
    text: str


@router.post("/predict_intent")
async def predict_endpoint(payload: TextIn):
    return predict_intent(payload.text)