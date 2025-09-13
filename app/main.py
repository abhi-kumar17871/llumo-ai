from fastapi import FastAPI
from .db import Database
from .routes import router

app = FastAPI(title="Employee Assessment API")

@app.on_event("startup")
async def startup():
    await Database.connect()

@app.on_event("shutdown")
async def shutdown():
    await Database.disconnect()

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Employee Assessment API - see /docs for usage"}
