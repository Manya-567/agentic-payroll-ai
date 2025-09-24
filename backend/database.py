from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Load .env
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)

# Database
db = client["agentic_payroll_ai"]

# Collections
employees_collection = db["employees"]
salary_collection = db["salaries"]
paystub_collection = db["paystubs"]

print("MongoDB Connected")
