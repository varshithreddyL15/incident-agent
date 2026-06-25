# Incident Response Agent

AI-powered incident analysis that gets smarter with every session.

## Stack
- **Backend:** Python, FastAPI
- **Frontend:** React, Vite
- **Memory:** Hindsight (Vectorize)
- **Runtime:** cascadeflow
- **LLM:** Groq (free tier)

## Run Locally

1. Clone the repo
2. Add your API keys to `.env`
3. `cd backend && pip install -r requirements.txt && uvicorn main:app --reload`
4. `cd frontend && npm install && npm run dev`
5. Open http://localhost:5173

## How It Works

1. Paste an error log
2. Agent recalls similar past incidents via Hindsight
3. cascadeflow routes to cheap model for simple logs, powerful model for critical ones
4. Response + fix is saved to memory for next time
5. Agent gets noticeably better after 3–5 interactions