from fastapi import FastAPI
from routers import catalog, reviewer
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Q3 Automatizador API",
    version="1.0.0",
    description="Backend simples da Q3 para catálogos e reviews 🚀"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou ["http://localhost:5173"] para ser mais seguro
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar os módulos
app.include_router(catalog.router)
app.include_router(reviewer.router)

@app.get("/")
def root():
    return {"status": "ok", "message": "API Q3 rodando com sucesso 🚀"}
