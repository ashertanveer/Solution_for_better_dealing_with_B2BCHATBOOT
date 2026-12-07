<div align="center">

# SPSL Logistics Chatbot .

### AI-powered B2B document question answering for logistics operations

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=white)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-5-646CFF?logo=vite&logoColor=white)](https://vitejs.dev/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey)](#license)

**Upload logistics documents. Ask questions naturally. Get grounded answers from your own knowledge base.**

</div>

> **SPSL** — Sitara Petroleum Service Limited

A full-stack document intelligence chatbot for B2B logistics teams. Administrators upload PDF or DOCX documents, the backend indexes their content with FAISS vector search, and clients can ask questions through a React interface.

## ✨ Features

- 📄 **Document ingestion** — Upload PDF and DOCX files from the admin interface
- 🔍 **Semantic retrieval** — Chunk, embed, and search documents using FAISS
- 💬 **B2B chat workspace** — Ask natural-language questions from the client page
- 🗃️ **Chat history** — Persist client names, questions, answers, and timestamps in SQLite
- 📚 **Retrieval-backed responses** — Answers are derived from the most relevant indexed document chunks
- ⚡ **Fast local workflow** — FastAPI backend plus a responsive Vite/React frontend
- 🧩 **Simple architecture** — Easy to understand, customize, and extend

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, React Router, Axios, Vite |
| Backend | Python, FastAPI, Uvicorn |
| Retrieval | Sentence Transformers, FAISS |
| Documents | PyPDF2, python-docx |
| Database | SQLite, SQLAlchemy |
| Configuration | python-dotenv |

## 🏗️ How It Works

```text
PDF / DOCX
    │
    ▼
Text extraction
    │
    ▼
512-token chunks with 50-token overlap
    │
    ▼
Sentence embeddings
    │
    ▼
FAISS vector index
    │
    ▼
Relevant chunks + user question
    │
    ▼
Chatbot response displayed in React
```

The backend stores uploaded files in `backend/uploads/`, saves the FAISS index as `backend/faiss_index.bin`, and persists conversation logs in SQLite.

## 📁 Project Structure

```text
.
├── backend/
│   ├── main.py          # FastAPI application and API routes
│   ├── rag.py           # Document processing and FAISS retrieval
│   ├── models.py        # API request and response models
│   ├── database.py      # SQLAlchemy database setup
│   └── requirements.txt # Backend dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx      # Routes and application shell
│   │   ├── ChatPage.jsx # Client chat interface
│   │   ├── AdminPage.jsx# Document upload interface
│   │   └── main.jsx     # React entry point
│   ├── package.json
│   └── vite.config.js
├── install_tools.bat    # Windows setup helper
└── README.md
```

## ✅ Prerequisites

- **Python 3.10 or newer**
- **Node.js 18 or newer**
- npm
- Windows, macOS, or Linux

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/usman-infinity/Solution_for_better_dealing_with_B2BCHATBOOT.git
cd Solution_for_better_dealing_with_B2BCHATBOOT
```

### 2. Configure the backend

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Optional environment file: create `backend/.env` if you add environment-based configuration later.

Start the API:

```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend runs at **http://localhost:8000**.

FastAPI's interactive documentation will be available at:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 3. Configure the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend is configured to run at **http://localhost:3000**.

| Page | URL |
|---|---|
| Chat | http://localhost:3000/ |
| Admin | http://localhost:3000/admin |

## 📖 Usage

1. Start the backend and frontend.
2. Open the **Admin** page.
3. Upload a PDF or DOCX logistics document.
4. Open the **Chat** page.
5. Enter a client name and ask a question.
6. Review the response generated from the indexed document content.

## 🔌 API Reference

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/upload` | Upload and index a PDF or DOCX file |
| `POST` | `/chat` | Submit a question and retrieve an answer |
| `GET` | `/logs` | Retrieve saved conversation records |

### Chat request

```json
{
  "client_name": "Acme Logistics",
  "question": "What are the delivery terms?"
}
```

## ⚙️ Configuration

| Setting | Default | Description |
|---|---|---|
| Frontend URL | `http://localhost:3000` | Allowed CORS origin |
| Backend URL | `http://localhost:8000` | FastAPI server address |
| Upload directory | `backend/uploads` | Uploaded PDF/DOCX storage |
| FAISS index | `backend/faiss_index.bin` | Persisted vector index |
| Chunk size | 512 tokens | Approximate text chunk size |
| Chunk overlap | 50 tokens | Context overlap between chunks |
| Retrieved chunks | Top 3 | Number of chunks used for each response |

## 🧪 Production Build

Create an optimized frontend build:

```bash
cd frontend
npm run build
```

The generated static files will be written to `frontend/dist/`.

Preview the build locally:

```bash
npm run preview
```

## ⚠️ Current Limitations

- Designed primarily for local development
- CORS is configured for `http://localhost:3000`
- No authentication or role-based access is included
- No production database migration workflow
- The existing response flow retrieves relevant document text directly
- The database and vector index should be backed up before major updates

## 🗺️ Roadmap

- [ ] Streaming chat responses
- [ ] Authentication and admin authorization
- [ ] Docker Compose deployment
- [ ] Document management and re-indexing controls
- [ ] Configurable embedding models and vector stores
- [ ] Cloud storage and managed database support
- [ ] Automated tests and CI workflows

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/your-feature
   ```

3. Commit your changes.
4. Push the branch.
5. Open a pull request.

Please keep changes focused and include setup or testing notes when relevant.

## 📄 License

No license is currently specified for this repository. Please contact the repository owner before using or distributing the project outside the source repository.

## 👤 Author

**Usman**

- GitHub: [@usman-infinity](https://github.com/usman-infinity)

<div align="center">

**Built for faster, document-grounded B2B logistics support.**

</div>
