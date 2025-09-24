from .core.agents import (
    contract_reader_agent,
    salary_breakdown_agent,
    compliance_mapper_agent,
    anomaly_detector_agent,
    paystub_generator_agent
)
from database import employees_collection, paystub_collection

def run_payroll_pipeline(employee_id: str, contract_path: str, month: str):
    # 1. Parse contract
    salary_json = contract_reader_agent(contract_path)

    # 2. Compute salary
    salary_breakup = salary_breakdown_agent(salary_json)

    # 3. Compliance mapping
    salary_validated = compliance_mapper_agent(salary_breakup)

    # 4. Anomaly detection
    result = anomaly_detector_agent(salary_validated)

    # 5. Generate Paystub
    pdf_path = paystub_generator_agent(result["salary_breakup"], employee_id, month)

    # Store in DB
    paystub_collection.insert_one({
        "employee_id": employee_id,
        "month": month,
        "salary_breakup": result["salary_breakup"],
        "flags": result["flags"],
        "pdf_path": pdf_path
    })

    return {"pdf_path": pdf_path, "flags": result["flags"]}
