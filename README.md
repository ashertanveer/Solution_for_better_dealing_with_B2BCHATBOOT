# SPSL Logistics Chatbot

A B2B logistics chatbot for SPSL (Sitara Petroleum Service Limited) built with FastAPI, React, FAISS, and SQLite.

## Features

- Admin file upload for PDF/DOCX documents
- File chunking, embedding, and FAISS vector search
- Client chat page with RAG answers from uploaded documents
- SQLite chat logs
- Local file storage in `/backend/uploads`

## Project Structure

```
spsl-chatbot/
├── backend/
│   ├── main.py
│   ├── rag.py
│   ├── models.py
│   ├── database.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── ChatPage.jsx
   │   │   └── AdminPage.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
└── README.md
```

## Setup

### Backend

1. Open a terminal in `e:\Project For Sitara\backend`
2. Create a Python environment and activate it.
3. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. No `.env` values are required for the backend at this time.

5. Start the backend:

```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

1. Open a terminal in `e:\Project For Sitara\frontend`
2. Install dependencies:

```powershell
npm install
```

3. Start the React app:

```powershell
npm run dev
```

### Use

- Client chat page: `http://localhost:3000/`
- Admin page: `http://localhost:3000/admin`

## Notes

- FAISS index is saved as `backend/faiss_index.bin`
- Chunk size is 512 tokens with 50-token overlap
- Top 3 chunks are retrieved per query
- The backend returns relevant document content directly from the FAISS retrieval results
