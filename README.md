# PDF Q&A

Upload a text-based PDF, ask a question, and read an answer based on the PDF. PostgreSQL stores passages and local embeddings. The app sends relevant passages to the configured answer provider.

## Run locally

Create a PostgreSQL database named `rag` if it does not exist. The backend creates its tables at startup. Use Python 3.11 and Node.js 22.12 or later.

In PowerShell, start the backend from the project folder.

```powershell
cd backend
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Edit `backend/.env` with your database URL and at least one provider API key. Configure the model variables if your account uses different model IDs. Start the backend from the same terminal.

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

In a second PowerShell terminal, start the frontend from the project folder.

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open http://localhost:5173. The first upload downloads the local embedding model. The upload size limit is 20 MB.

FastAPI extracts text with PyMuPDF and searches PostgreSQL passages using local embeddings. It tries configured providers in the order Gemini, OpenAI, Claude. A provider error or invalid response moves the request to the next configured provider. If the retrieved passages do not support an answer, the app displays that result.
