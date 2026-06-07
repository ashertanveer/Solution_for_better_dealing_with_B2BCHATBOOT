from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from database import ChatLog, get_session, init_db
from models import ChatRequest, ChatResponse
from rag import RAGManager

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

app = FastAPI(title="SPSL Logistics Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag_manager = RAGManager()

@app.on_event("startup")
def startup_event():
    init_db()
    rag_manager.load_state()

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    if file.content_type not in (
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ):
        raise HTTPException(status_code=400, detail="File must be PDF or DOCX.")

    upload_dir = Path(__file__).parent / "uploads"
    upload_dir.mkdir(exist_ok=True)
    file_path = upload_dir / file.filename

    with file_path.open("wb") as buffer:
        buffer.write(await file.read())

    rag_manager.add_document(file_path)
    return {"detail": "File uploaded and indexed successfully."}

@app.post("/chat", response_model=ChatResponse)
def chat(chat_request: ChatRequest):
    answer = rag_manager.answer_question(chat_request.question)

    with get_session() as session:
        session.add(
            ChatLog(
                client_name=chat_request.client_name,
                question=chat_request.question,
                answer=answer,
            )
        )
        session.commit()

    return ChatResponse(answer=answer)

@app.get("/logs")
def get_logs():
    with get_session() as session:
        logs = session.query(ChatLog).order_by(ChatLog.timestamp.desc()).all()
        return [
            {
                "id": log.id,
                "client_name": log.client_name,
                "question": log.question,
                "answer": log.answer,
                "timestamp": log.timestamp.isoformat(),
            }
            for log in logs
        ]
