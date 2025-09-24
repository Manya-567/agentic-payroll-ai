def fetch_rag_tax_rules(region: str = "IN") -> dict:
    """
    Stub for RAG-enabled rule fetch
    """
    return {
        "PF_CAP": 15000,
        "ESI_MAX": 21000,
        "TDS_THRESHOLD": 250000
    }

def generate_pdf_paystub(employee_id: str, month: str, salary_breakup: dict) -> str:
    """
    Stub: Generate a PDF paystub
    """
    pdf_path = f"paystubs/{employee_id}_{month}.pdf"
    with open(pdf_path, "w") as f:
        f.write(f"Paystub for {employee_id} - {month}\n{salary_breakup}")
    return pdf_path
