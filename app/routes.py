import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.security import OAuth2PasswordRequestForm

from . import crud
from .models import EmployeeCreate, EmployeeUpdate, Token
from .auth import get_current_user, create_access_token, authenticate_user

router = APIRouter()

@router.post("/auth/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await authenticate_user(form_data)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    token_expires = datetime.timedelta(minutes=60)
    token = create_access_token({"sub": user}, expires_delta=token_expires)
    return {"access_token": token, "token_type": "bearer"}

@router.post("/employees")
async def create(employee: EmployeeCreate, current_user: str = Depends(get_current_user)):
    return await crud.create_employee(employee.dict())

@router.get("/employees/{employee_id}")
async def get(employee_id: str):
    return await crud.get_employee(employee_id)

@router.put("/employees/{employee_id}")
async def update(employee_id: str, updates: EmployeeUpdate, current_user: str = Depends(get_current_user)):
    return await crud.update_employee(employee_id, updates.dict(exclude_unset=True))

@router.delete("/employees/{employee_id}")
async def delete(employee_id: str, current_user: str = Depends(get_current_user)):
    return await crud.delete_employee(employee_id)

@router.get("/employees")
async def list_employees(
    department: str = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
):
    query = {"department": department} if department else {}
    skip = (page - 1) * limit
    items = await crud.list_employees(query, skip, limit)
    return {"page": page, "limit": limit, "items": items}

@router.get("/employees/avg-salary")
async def avg_salary():
    return await crud.avg_salary()

@router.get("/employees/search")
async def search(skill: str):
    if not skill:
        raise HTTPException(status_code=400, detail="Skill required")
    return await crud.search_by_skill(skill)
