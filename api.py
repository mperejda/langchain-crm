"""
FastAPI server — exposes the CRM agent as a REST API.
Run: uvicorn api:app --reload
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import build_agent

app = FastAPI(title="LangChain CRM Assistant", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Single shared agent instance (preserves memory across HTTP calls)
agent_executor = build_agent()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    input_tokens: int = 0


@app.get("/")
def root():
    return {"status": "ok", "service": "LangChain CRM Assistant"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    try:
        result = agent_executor.invoke({"input": req.message})
        return ChatResponse(response=result["output"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/contacts")
def get_contacts():
    """Direct endpoint to list all contacts (bypasses agent)."""
    from crm_service import list_contacts
    return list_contacts()
