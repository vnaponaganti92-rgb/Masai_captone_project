from fastapi import FastAPI
from pydantic import BaseModel

from support_assistant.graph import graph
from support_assistant.schemas import SupportResponse


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Zepto Support Assistant",
    description="GenAI support assistant using LangGraph, ChromaDB and local embeddings.",
    version="1.0.0",
)


# ============================================================
# REQUEST MODEL
# ============================================================

class AskRequest(BaseModel):
    query: str


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/")
def root():
    return {
        "message": "Zepto Support Assistant is running"
    }


# ============================================================
# POST /ask
# ============================================================

@app.post(
    "/ask",
    response_model=SupportResponse
)
def ask(request: AskRequest):

    result = graph.invoke({
        "query": request.query
    })

    response = SupportResponse(
        answer=result["answer"],
        sources=result.get("sources", []),
        confidence=result.get("confidence", 1.0),
    )

    return response