
from pydantic import BaseModel, Field, ConfigDict


class DepartmentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)


class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    email: str = Field(min_length=5, max_length=100)
    department_id: int


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department_id: int

    model_config = ConfigDict(from_attributes=True)


# Employee response with department name
class EmployeeWithDepartmentResponse(BaseModel):
    id: int
    name: str
    email: str
    department_name: str

    model_config = ConfigDict(from_attributes=True)


# Project creation
class ProjectCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)


# Small employee object inside project response
class EmployeeSummary(BaseModel):
    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)


# Project response with employee details
class ProjectResponse(BaseModel):
    id: int
    name: str
    employees: list[EmployeeSummary]

    model_config = ConfigDict(from_attributes=True)
