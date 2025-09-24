import sys
import os

# Add backend folder to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from app.routes import user

app = FastAPI(title="Agentic Payroll AI")

app.include_router(user.router, prefix="/api")

@app.get("/health")
async def health_check():
    return {"status": "ok"}
