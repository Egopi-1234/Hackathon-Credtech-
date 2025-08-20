from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import load_model, predict_score
from explainability import explain_score
import uvicorn

app = FastAPI(title="Eleven-CredTech Credit Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = load_model()

@app.get("/")
def root():
    return {"message": "Credit Intelligence API Running"}

@app.get("/score/{issuer_id}")
def get_score(issuer_id: str):
    score = predict_score(model, issuer_id)
    explanation = explain_score(model, issuer_id)
    return {"issuer_id": issuer_id, "score": score, "explanation": explanation}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
