
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Table
)
from sqlalchemy.orm import relationship

from database import Base


# Many-to-Many association table
employee_project = Table(
    "employee_project",
    Base.metadata,
    Column(
        "employee_id",
        Integer,
        ForeignKey("employees.id"),
        primary_key=True
    ),
    Column(
        "project_id",
        Integer,
        ForeignKey("projects.id"),
        primary_key=True
    )
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)

    # One department has many employees
    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)

    department_id = Column(
        Integer,
        ForeignKey("departments.id"),
        nullable=False
    )

    # Many employees belong to one department
    department = relationship(
        "Department",
        back_populates="employees"
    )

    # One employee can work on many projects
    projects = relationship(
        "Project",
        secondary=employee_project,
        back_populates="employees"
    )


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # One project can have many employees
    employees = relationship(
        "Employee",
        secondary=employee_project,
        back_populates="projects"
    )
