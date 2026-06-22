from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime

app = FastAPI(title="Employee API", version="1.0.0")

# --- In-memory list as "database" ---
employees_list: list[dict] = []
id_counter = 1


# --- Pydantic Schemas ---

class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    salary: float
    role: Optional[str] = "Employee"

    @field_validator("salary")
    @classmethod
    def salary_positive(cls, v):
        if v <= 0:
            raise ValueError("Salary must be greater than 0")
        return v

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: str
    salary: float
    role: str
    created_at: str


# --- Routes ---

@app.get("/")
def root():
    return {"message": "Employee API running!", "total_employees": len(employees_list)}


@app.post("/employees", response_model=EmployeeResponse, status_code=201)
def create_employee(employee: EmployeeCreate):
    global id_counter

    # Check duplicate email
    for emp in employees_list:
        if emp["email"] == employee.email:
            raise HTTPException(status_code=400, detail=f"Email '{employee.email}' already exists")

    new_employee = {
        "id": id_counter,
        "name": employee.name,
        "email": employee.email,
        "department": employee.department,
        "salary": employee.salary,
        "role": employee.role,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    employees_list.append(new_employee)
    id_counter += 1

    return new_employee


@app.get("/employees", response_model=list[EmployeeResponse])
def get_all_employees():
    return employees_list


@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):
    for emp in employees_list:
        if emp["id"] == employee_id:
            return emp
    raise HTTPException(status_code=404, detail=f"Employee ID {employee_id} not found")


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    for i, emp in enumerate(employees_list):
        if emp["id"] == employee_id:
            removed = employees_list.pop(i)
            return {"message": f"Employee '{removed['name']}' (ID: {employee_id}) deleted successfully"}
    raise HTTPException(status_code=404, detail=f"Employee ID {employee_id} not found")

print(employees_list)
