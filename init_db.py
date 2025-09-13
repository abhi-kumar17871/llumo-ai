"""Run this to create the employees collection with a JSON schema validator and a unique index on employee_id.

Usage: python init_db.py
"""
from pymongo import MongoClient, errors
import os
from dotenv import load_dotenv

load_dotenv()
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "assessment_db")

client = MongoClient(MONGODB_URI)
db = client[DB_NAME]

validator = {
    "$jsonSchema": {
        "bsonType": "object",
        "required": ["employee_id", "name", "department", "salary", "joining_date", "skills"],
        "properties": {
            "employee_id": {"bsonType": "string"},
            "name": {"bsonType": "string"},
            "department": {"bsonType": "string"},
            "salary": {"bsonType": ["double", "int"], "minimum": 0},
            "joining_date": {"bsonType": "date"},
            "skills": {"bsonType": "array", "items": {"bsonType": "string"}}
        }
    }
}

try:
    db.create_collection("employees", validator=validator)
    print("Created collection 'employees' with schema validator")
except errors.CollectionInvalid:
    # If it already exists, modify validator
    db.command({
        "collMod": "employees",
        "validator": validator,
        "validationLevel": "moderate"
    })
    print("Updated validator for existing collection 'employees'")

# create unique index on employee_id
idx = db.employees.create_index("employee_id", unique=True)
print("Created index:", idx)
print("Done.")
