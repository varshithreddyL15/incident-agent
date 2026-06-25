from fastapi import FastAPI
try:
    from fastapi.middleware.cors import CORSMiddleware
except ImportError:
    from starlette.middleware.cors import CORSMiddleware
from models import IncidentRequest, IncidentResponse
from agent import analyze_incident
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Incident Response Agent")

# Allow React frontend to talk to this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze", response_model=IncidentResponse)
async def analyze(request: IncidentRequest):
    result = analyze_incident(
        session_id=request.session_id,
        log=request.log,
        severity=request.severity
    )
    return IncidentResponse(**result)

@app.get("/health")
def health():
    return {"status": "ok"}