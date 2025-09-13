import datetime
from pymongo.errors import DuplicateKeyError
from fastapi import HTTPException
from .db import Database

def serialize_employee(doc: dict) -> dict:
    if not doc:
        return doc
    return {
        "_id": str(doc.get("_id")),
        "employee_id": doc.get("employee_id"),
        "name": doc.get("name"),
        "department": doc.get("department"),
        "salary": doc.get("salary"),
        "joining_date": doc.get("joining_date").isoformat() if doc.get("joining_date") else None,
        "skills": doc.get("skills"),
    }

async def create_employee(doc: dict):
    # convert joining_date (date) to datetime for Mongo
    doc["joining_date"] = datetime.datetime.combine(doc["joining_date"], datetime.time())
    try:
        res = await Database.db.employees.insert_one(doc)
        created = await Database.db.employees.find_one({"_id": res.inserted_id})
        return serialize_employee(created)
    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="employee_id must be unique")

async def get_employee(employee_id: str):
    doc = await Database.db.employees.find_one({"employee_id": employee_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Employee not found")
    return serialize_employee(doc)

async def update_employee(employee_id: str, updates: dict):
    if not updates:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    if "joining_date" in updates:
        updates["joining_date"] = datetime.datetime.combine(updates["joining_date"], datetime.time())
    result = await Database.db.employees.update_one({"employee_id": employee_id}, {"$set": updates})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Employee not found")
    return await get_employee(employee_id)

async def delete_employee(employee_id: str):
    result = await Database.db.employees.delete_one({"employee_id": employee_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"detail": "Employee deleted successfully"}

async def list_employees(query: dict, skip: int, limit: int):
    cursor = Database.db.employees.find(query).sort("joining_date", -1).skip(skip).limit(limit)
    items = []
    async for doc in cursor:
        items.append(serialize_employee(doc))
    return items

async def avg_salary():
    pipeline = [{"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}}]
    cursor = Database.db.employees.aggregate(pipeline)
    result = []
    async for doc in cursor:
        result.append({"department": doc["_id"], "avg_salary": round(doc["avg_salary"], 2)})
    return result

async def search_by_skill(skill: str):
    query = {"skills": {"$regex": skill, "$options": "i"}}
    cursor = Database.db.employees.find(query)
    items = []
    async for doc in cursor:
        items.append(serialize_employee(doc))
    return items
