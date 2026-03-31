from fastapi import FastAPI
from src.shared.schemas import TestData, EvalResult
from src.core.graph import run_eval
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Eval API")

@app.post("/evaluate", response_model=EvalResult)
async def evaluate_test(data: TestData):
    result = run_eval(data)
    return result

@app.get("/health")
def health():
    return {"status": "ok"}