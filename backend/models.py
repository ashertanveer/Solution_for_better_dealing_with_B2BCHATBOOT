from pydantic import BaseModel

class ChatRequest(BaseModel):
    client_name: str
    question: str

class ChatResponse(BaseModel):
    answer: str
