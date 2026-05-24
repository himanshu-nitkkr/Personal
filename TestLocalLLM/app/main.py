from fastapi import FastAPI
from app.routers import items

app = FastAPI(title="Inventory Management", version="0.1.0")

app.include_router(items.router)

@app.get("/")
def read_root():
    return {"status": "ok", "service": "inventory"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
