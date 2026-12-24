
from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session, selectinload

import models
import schemas

from database import engine, get_db


app = FastAPI()

models.Base.metadata.create_all(bind=engine)


# CREATE DEPARTMENT
@app.post(
    "/departments",
    response_model=schemas.DepartmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_department(
    department: schemas.DepartmentCreate,
    db: Session = Depends(get_db)
):
    new_department = models.Department(
        name=department.name
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department


# CREATE EMPLOYEE
@app.post(
    "/employees",
    response_model=schemas.EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    department = db.query(models.Department).filter(
        models.Department.id == employee.department_id
    ).first()

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    new_employee = models.Employee(
        **employee.model_dump()
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# CREATE PROJECT
@app.post(
    "/projects",
    response_model=schemas.ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_project(
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db)
):
    new_project = models.Project(
        name=project.name
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


# ADD EMPLOYEE TO PROJECT
@app.post(
    "/projects/{project_id}/employees/{employee_id}",
    response_model=schemas.ProjectResponse
)
def add_employee_to_project(
    project_id: int,
    employee_id: int,
    db: Session = Depends(get_db)
):
    project = db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()

    if project is None:
        raise HTTPException(
            status_code=404,
            detail=f"Project with id {project_id} not found"
        )

    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail=f"Employee with id {employee_id} not found"
        )

    # Prevent duplicate assignment
    if employee in project.employees:
        raise HTTPException(
            status_code=409,
            detail="Employee already assigned to this project"
        )

    project.employees.append(employee)

    db.commit()
    db.refresh(project)

    return project


# GET ALL EMPLOYEES WITH DEPARTMENT NAME
@app.get(
    "/employees",
    response_model=list[schemas.EmployeeWithDepartmentResponse]
)
def get_employees(db: Session = Depends(get_db)):

    employees = (
        db.query(models.Employee)
        .options(selectinload(models.Employee.department))
        .all()
    )

    return [
        {
            "id": employee.id,
            "name": employee.name,
            "email": employee.email,
            "department_name": employee.department.name
        }
        for employee in employees
    ]


# GET ALL PROJECTS WITH EMPLOYEES
@app.get(
    "/projects",
    response_model=list[schemas.ProjectResponse]
)
def get_projects(db: Session = Depends(get_db)):

    projects = (
        db.query(models.Project)
        .options(selectinload(models.Project.employees))
        .all()
    )

    return projects


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
