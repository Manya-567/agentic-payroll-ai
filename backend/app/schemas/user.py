from pydantic import BaseModel
from typing import Optional, Dict, Any

class EmployeeContract(BaseModel):
    employee_id: str
    contract_file_path: str  # local path or S3/URL

class SalaryBreakup(BaseModel):
    employee_id: str
    gross_salary: float
    net_salary: float
    deductions: Dict[str, float]
    earnings: Dict[str, float]

class Paystub(BaseModel):
    employee_id: str
    month: str
    pdf_path: str
