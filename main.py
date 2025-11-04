
from fastapi import FastAPI
from models import ChatRequest
from services.portfolio import analyze_portfolio
from utils.llm import generate_response

app = FastAPI()

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    analysis = analyze_portfolio(request.user_input)
    response = generate_response(request.message, analysis)
    return {"response": response}
