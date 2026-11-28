from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from classifier import classify_ticket

class TicketBase(BaseModel):
    text:str = Field(..., min_length=4, max_length=400)

class TicketFields(BaseModel):
    category:str = Field(..., description="Category of the ticket")
    urgency:str = Field(...,description="Urgency of the ticket(low,medium,high)")
    summary:str = Field(...,description="Summary of the ticket")

api = FastAPI()

@api.get("/health")
def get_health():
    return {'status': 'ok'}

@api.post("/classify",response_model=TicketFields)
def classify(ticket:TicketBase):
    try:
        result = classify_ticket(ticket.text)
    except Exception:
        raise HTTPException(status_code=502, detail="Classifier service failed")
    if result is None:
        raise HTTPException(status_code=502, detail="Model returned an invalid answer")
    return result

@api.get("/")
def read_index():
    return FileResponse("index.html")
