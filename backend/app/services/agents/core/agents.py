from typing import Dict
from .tools import fetch_rag_tax_rules, generate_pdf_paystub

# 1️⃣ Employee Contract Reader Agent
def contract_reader_agent(contract_path: str) -> Dict:
    """
    Parse contract PDF/DOCX and return structured salary JSON
    """
    # Stub: replace with real parsing
    salary_json = {
        "Basic": 30000,
        "HRA": 10000,
        "LTA": 2000,
        "Bonus": 5000,
        "PF": 1800,
        "ESI": 500
    }
    return salary_json

# 2️⃣ Salary Breakdown Agent
def salary_breakdown_agent(salary_data: Dict) -> Dict:
    gross = sum([v for k, v in salary_data.items() if k not in ["PF", "ESI"]])
    deductions = {k: v for k, v in salary_data.items() if k in ["PF", "ESI"]}
    net = gross - sum(deductions.values())
    return {"gross_salary": gross, "net_salary": net, "deductions": deductions, "earnings": salary_data}

# 3️⃣ Compliance Mapper Agent (RAG-Enabled)
def compliance_mapper_agent(salary_breakup: Dict, region: str = "IN") -> Dict:
    """
    Fetch latest PF/ESI/TDS rules via RAG and validate salary deductions
    """
    rules = fetch_rag_tax_rules(region)
    # Apply rules (stub)
    if salary_breakup["deductions"]["PF"] > rules["PF_CAP"]:
        salary_breakup["deductions"]["PF"] = rules["PF_CAP"]
    return salary_breakup

# 4️⃣ Anomaly & Flag Detector Agent
def anomaly_detector_agent(salary_breakup: Dict, historical_data: Dict = None) -> Dict:
    flags = []
    if salary_breakup["deductions"]["PF"] > 15000:
        flags.append("PF exceeds cap")
    return {"salary_breakup": salary_breakup, "flags": flags}

# 5️⃣ Paystub & Form Generator Agent
def paystub_generator_agent(salary_breakup: Dict, employee_id: str, month: str) -> str:
    pdf_path = generate_pdf_paystub(employee_id, month, salary_breakup)
    return pdf_path
