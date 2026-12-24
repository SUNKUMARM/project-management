from typing import List
from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, get_db

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.post("/create-department", response_model=schemas.DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(department: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    new_department = models.Department(name=department.name)
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department

@app.post("/create-employee", response_model=schemas.EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    new_employee = models.Employee(
        **employee.model_dump(),
        department_id=employee.department_id,
    )
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

@app.post("/create-project", response_model=schemas.ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    new_project = models.Project(
        **project.model_dump(),
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project

@app.post("/add-employee-to-project/projects/{project_id}/employees/{employee_id}", response_model=schemas.ProjectResponse, status_code=status.HTTP_200_OK)
def add_employee_to_project(project_id: int, employee_id: int, db: Session = Depends(get_db)):
    project = db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project with id {project_id} not found",
        )
    
    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with id {employee_id} not found",
        )
    
    project.employees.append(employee)
    db.commit()
    db.refresh(project)
    return project


@app.get("/employees", response_model=List[schemas.EmployeeResponse], status_code=status.HTTP_200_OK)
def get_employees(db: Session = Depends(get_db)):
    employees = (
        db.query(models.Employee, models.Department.name.label("department_name"))
        .join(models.Department, models.Employee.department_id == models.Department.id)
        .all()
    )
    return [
        {
            "id": employee.id,
            "name": employee.name,
            "email": employee.email,
            "department_name": department_name,
        }
        for employee, department_name in employees
    ]
 
@app.get("/projects", response_model=List[schemas.ProjectResponse], status_code=status.HTTP_200_OK)
def get_projects(db: Session = Depends(get_db)):
    projects = (
        db.query(models.Project, models.Employee.name.label("employee_name"))
        .join(models.Employee, models.Project.employees == models.Employee.id)
        .all()
    )
    return [
        {
            "id": project.id,
            "name": project.name,
            "employees": [employee.name for employee in project.employees],
        }
        for project, employee_name in projects
    ]


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)