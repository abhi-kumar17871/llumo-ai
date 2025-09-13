# 🚀 FastAPI + MongoDB Employee Assessment

This project implements the **Employee Assessment API** using **FastAPI** and **MongoDB**, fulfilling all the required features:

- ✅ CRUD Operations  
- ✅ Querying & Aggregation  
- ✅ Bonus Features (pagination, unique index, JSON Schema validation, JWT authentication)  

---

## 📂 Project Structure

```plaintext
employee-assessment/
│── app/
│   ├── __init__.py
│   ├── main.py        # FastAPI app entrypoint
│   ├── db.py          # MongoDB client & connection
│   ├── models.py      # Pydantic models (Employee, Token, etc.)
│   ├── auth.py        # JWT authentication logic
│   ├── crud.py        # Database CRUD helper functions
│   ├── routes.py      # API route definitions (employees, auth)
│
│── init_db.py         # Creates JSON Schema validator + unique index
│── requirements.txt   # Dependencies
│── .env.example       # Example environment variables
│── README.md          # Documentation
```
---

## ⚙️ Setup & Run Instructions

### 1. Prerequisites
- Install **MongoDB** locally (default port: `27017`)
- Python 3.11+ (⚠️ Avoid Python 3.13 due to `pydantic v1` issues)

### 2. Clone Repo & Create Virtual Environment
```bash
git clone <your-repo-url>
cd employee-assessment

python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.\.venv\Scriptsctivate    # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Copy `.env.example` → `.env` and edit if needed:
```ini
MONGODB_URI=mongodb://localhost:27017
DB_NAME=assessment_db
SECRET_KEY=supersecretkey123
ACCESS_TOKEN_EXPIRE_MINUTES=60
ADMIN_USERNAME=admin
ADMIN_PASSWORD=secret
```

### 5. Initialize Database (optional, enforces schema + index)
```bash
python init_db.py
```

### 6. Run the Server
```bash
uvicorn app.main:app --reload
```

Swagger Docs: 👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔑 Authentication
- Token endpoint: `/auth/token`
- Default credentials (from `.env.example`):
  - **username:** `admin`
  - **password:** `secret`
- Use returned `access_token` as Bearer token in protected routes.

Example:
```bash
curl -X POST "http://127.0.0.1:8000/auth/token"   -H "Content-Type: application/x-www-form-urlencoded"   -d "username=admin&password=secret"
```

Response:
```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

Use in protected routes:
```
Authorization: Bearer <JWT_TOKEN>
```

---

## 📌 API Endpoints

### Section 2: Core CRUD
- **POST /employees** → Create employee (JWT protected, unique `employee_id`)  
- **GET /employees/{employee_id}** → Get employee by ID (404 if not found)  
- **PUT /employees/{employee_id}** → Update employee (partial updates, JWT protected)  
- **DELETE /employees/{employee_id}** → Delete employee (JWT protected)  

### Section 3: Querying & Aggregation
- **GET /employees?department=Engineering&page=1&limit=10** → List employees by department (sorted by `joining_date`, paginated)  
- **GET /employees/avg-salary** → Average salary per department  
- **GET /employees/search?skill=Python** → Employees by skill (case-insensitive search)  

---

## 🧪 Example curl Commands

### 🔑 Get Token
```bash
curl -X POST "http://127.0.0.1:8000/auth/token"   -H "Content-Type: application/x-www-form-urlencoded"   -d "username=admin&password=secret"
```

### ➕ Create Employee
```bash
curl -X POST "http://127.0.0.1:8000/employees"   -H "Authorization: Bearer <TOKEN>"   -H "Content-Type: application/json"   -d '{"employee_id":"E123","name":"John Doe","department":"Engineering","salary":75000,"joining_date":"2023-01-15","skills":["Python","MongoDB","APIs"]}'
```

### 📖 Get Employee
```bash
curl http://127.0.0.1:8000/employees/E123
```

### ✏️ Update Employee
```bash
curl -X PUT "http://127.0.0.1:8000/employees/E123"   -H "Authorization: Bearer <TOKEN>"   -H "Content-Type: application/json"   -d '{"salary":80000}'
```

### ❌ Delete Employee
```bash
curl -X DELETE "http://127.0.0.1:8000/employees/E123"   -H "Authorization: Bearer <TOKEN>"
```

### 📂 List by Department
```bash
curl "http://127.0.0.1:8000/employees?department=Engineering&page=1&limit=10"
```

### 💰 Average Salary
```bash
curl http://127.0.0.1:8000/employees/avg-salary
```

### 🔍 Search by Skill
```bash
curl "http://127.0.0.1:8000/employees/search?skill=python"
```

---

## 📝 Notes
- Run `init_db.py` once to enforce **schema validation** & **unique index** in Mongo.  
- `joining_date` is stored as a **date** in Mongo (good for sorting/filtering).  
- All write routes (POST, PUT, DELETE) are **JWT protected**.  

---

## 🎯 Assignment Coverage
- **Core CRUD APIs** ✅  
- **Department listing with sort** ✅  
- **Average salary aggregation** ✅  
- **Search by skill** ✅  
- **Bonus: Pagination, unique index, schema validation, JWT** ✅  
