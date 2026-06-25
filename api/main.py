from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="API de Manutenção Preditiva", version="0.4.0")

@app.get("/")
def home():
    return {"mensagem": "API em execução", "status": "online"}

@app.get("/health")
def health():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}

@app.post("/predict")
def predict(dados: dict):
    return {
        "classe_prevista": 0,
        "descricao": "Predição simulada para preparação de deploy",
        "model_version": "0.4.0"
    }
