import logging

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import engine, Base, get_db
from app import models, schemas


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI()

@app.get("/api/v1/students", response_model=list[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    return students


@app.get("/api/v1/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
    
        )
    logger.info("Student with ID %s retrieved successfully", student_id)

    return student

@app.post(
    "/api/v1/students",
    response_model=schemas.StudentResponse,
    status_code=201
 )
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Student(
        name=student.name,
        age=student.age,
        email=student.email
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    logger.info("Student created successfully with ID: %s", new_student.id)

    return new_student

@app.put(
    "/api/v1/students/{student_id}",
    response_model=schemas.StudentResponse
)
def update_student(
    student_id: int,
    updated_student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = updated_student.name
    student.age = updated_student.age
    student.email = updated_student.email

    db.commit()
    db.refresh(student)

    logger.info("Student ID %s updated successfully", student_id)

    return student

@app.delete("/api/v1/students/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
    )

    db.delete(student)
    db.commit()

    logger.info("Student ID %s deleted successfully", student_id)

    return None


@app.get("/healthcheck")
def healthcheck(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        logger.exception("Health check failed: database unavailable")
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


