from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import uuid

app = FastAPI()

# -----------------------------------------------
# Pydantic Model — Request/Response shape define
# -----------------------------------------------
class Student(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., ge=1, le=100)
    department: str
    email: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    department: Optional[str] = None
    email: Optional[str] = None

# -----------------------------------------------
# In-memory DB (list — no MySQL needed now)
# -----------------------------------------------
students = {}

# -----------------------------------------------
# CREATE — POST
# -----------------------------------------------
@app.post("/students", status_code=201)
def create_student(student: Student):
    id = str(uuid.uuid4())
    students[id] = student.dict()
    return {"id": id, "message": "Student created", "data": students[id]}

# -----------------------------------------------
# READ ALL — GET
# -----------------------------------------------
@app.get("/students")
def get_all_students():
    return {"total": len(students), "students": students}

# -----------------------------------------------
# READ ONE — GET by ID
# -----------------------------------------------
@app.get("/students/{id}")
def get_student(id: str):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[id]

# -----------------------------------------------
# UPDATE — PUT (full update)
# -----------------------------------------------
@app.put("/students/{id}")
def update_student(id: str, student: Student):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    students[id] = student.dict()
    return {"message": "Student updated", "data": students[id]}

# -----------------------------------------------
# PARTIAL UPDATE — PATCH
# -----------------------------------------------
@app.patch("/students/{id}")
def partial_update(id: str, student: UpdateStudent):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    stored = students[id]
    update_data = student.dict(exclude_unset=True)  # only sent fields
    stored.update(update_data)
    students[id] = stored
    return {"message": "Student partially updated", "data": students[id]}

# -----------------------------------------------
# DELETE — DELETE
# -----------------------------------------------
@app.delete("/students/{id}")
def delete_student(id: str):
    if id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    deleted = students.pop(id)
    return {"message": "Student deleted", "data": deleted}