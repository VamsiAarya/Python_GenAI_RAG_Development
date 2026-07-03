from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class Employee(BaseModel):
    id: int = Field(..., description="The unique identifier for the employee")
    name: str = Field(..., min_length=3, max_length=50,description="The name of the employee")
    age: Optional[int] = Field(None, le= 50, description="The age of the employee", examples=[30, 40, 50])
    department: str = Field(..., description="The department where the employee works")
    skills: List[str] = Field(..., description="A list of skills the employee possesses")
    additional_info: Dict[str, str] = Field({}, description="Additional information about the employee")


# Example usage of the Employee model
employee_data = {
    "id": 1,
    "name": "Alice Smith",
    "age": 30,
    "department": "Engineering",
    "skills": ["Python", "Django", "REST APIs"],
    "additional_info": {"hobby": "cycling", "city": "New York"}
}

employee = Employee(**employee_data)
print(employee)