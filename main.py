from fastapi import FastAPI
from pydantic import BaseModel
from generate import generate_answer

app = FastAPI(title="E-Commerce Support RAG API")

class QueryRequest(BaseModel):
    question:str
    k:int = 3

class QueryResponse(BaseModel):
    question:str
    answer:str
    sources:list[str]

@app.post("/ask",response_model=QueryResponse)
def ask_policy(request:QueryRequest):
    answer,sources= generate_answer(request.question,k=request.k)
    return QueryResponse(question=request.question,answer=answer,sources=sources)