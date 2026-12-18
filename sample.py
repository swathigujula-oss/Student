from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(title="Student Management System")

# Student data model
class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary student database
students = {
    1: {"name": "Rahul", "age": 21, "course": "Python"},
    2: {"name": "Priya", "age": 22, "course": "Data Science"},
    3: {"name": "Amit", "age": 23, "course": "Machine Learning"}
}


# HOME ROUTE
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System"}


# 1. GET - Display all students
@app.get("/students")
def get_all_students():
    return students


# 2. GET - Display student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# 3. POST - Add a new student
@app.post("/students")
def add_student(student_id: int, student: Student):

    if student_id in students:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student added successfully",
        "student_id": student_id,
        "student": students[student_id]
    }


# 4. PUT - Update student details
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }


# 5. DELETE - Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted_student
    }