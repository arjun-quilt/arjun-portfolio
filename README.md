# Arjun Manikandan Portfolio

Interactive data engineering and backend portfolio for Arjun Manikandan.

## Stack

- Frontend: React, TypeScript, Vite, Tailwind CSS, Framer Motion
- Backend: FastAPI, Python, OpenAI API
- Knowledge base: `backend/knowledge_base.md`

## Local Run

Backend:

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Frontend uses:

```env
VITE_API_URL=http://localhost:8000
```

Backend uses:

```env
OPENAI_API_KEY=your_openai_api_key
# Optional: defaults to gpt-5.6-luna
OPENAI_MODEL=gpt-5.6-luna
```

## Deploy

Backend on Render:

```text
Root Directory: backend
Build Command: pip install -r requirements.txt
Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
```

Frontend on Vercel:

```text
Root Directory: frontend
Build Command: npm run build
Output Directory: dist
```

Set Vercel environment variable:

```env
VITE_API_URL=https://your-render-backend-url
```

Add `OPENAI_API_KEY` (and optionally `OPENAI_MODEL`) to the backend host's
environment variables. Never add either value to the frontend or commit it to Git.
