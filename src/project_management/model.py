from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from project_management.database import Base


employee_project = Table(
    "employee_project",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    employees = relationship(
        "Employee",
        back_populates="department",
        secondary=employee_project,
    )

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, index=True, unique=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship(
        "Department",
        back_populates="employees"
    )

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    employees = relationship(
        "Employee", 
        back_populates="projects",
        secondary=employee_project,
    )