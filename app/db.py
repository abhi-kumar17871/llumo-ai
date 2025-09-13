import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "assessment_db")

class Database:
    client: AsyncIOMotorClient = None
    db = None

    @classmethod
    async def connect(cls):
        cls.client = AsyncIOMotorClient(MONGODB_URI)
        cls.db = cls.client[DB_NAME]
        # Ensure unique index on employee_id
        try:
            await cls.db.employees.create_index("employee_id", unique=True)
        except Exception:
            pass

    @classmethod
    async def disconnect(cls):
        if cls.client:
            cls.client.close()
