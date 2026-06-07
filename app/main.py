from fastapi import FastAPI

from app.models import ChatRequest, ChatResponse

app = FastAPI(
    title="AI Knowledge Assistant",
    version="0.1.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    return ChatResponse(
        answer=f"Received your message: {request.message}"
    )
