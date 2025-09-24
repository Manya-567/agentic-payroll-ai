
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import APIRouter, UploadFile, File
from app.services.agents.agent_main import run_payroll_pipeline
import shutil, os

router = APIRouter()

@router.post("/process-contract/")
async def process_contract(employee_id: str, month: str, file: UploadFile = File(...)):
    save_path = f"contracts/{file.filename}"
    os.makedirs("contracts", exist_ok=True)
    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    result = run_payroll_pipeline(employee_id, save_path, month)
    return {"status": "success", "pdf_path": result["pdf_path"], "flags": result["flags"]}
