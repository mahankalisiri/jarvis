from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_service import RagService
import uvicorn

app = FastAPI(title="Jarvis API")
rag_service = None

class Query(BaseModel):
    text: str

@app.on_event("startup")
async def startup_event():
    global rag_service
    rag_service = RagService()

@app.post("/ask")
async def ask(query: Query):
    if not rag_service:
        raise HTTPException(status_code=503, detail="Service initializing")
    response = rag_service.ask(query.text)
    return {"response": response}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
