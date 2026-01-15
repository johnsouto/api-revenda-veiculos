from fastapi import FastAPI

app = FastAPI(
    title="API Revenda de Veículos",
    description="API para gerenciamento de veículos, clientes e vendas",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "API da Revenda de Veículos está online"}
