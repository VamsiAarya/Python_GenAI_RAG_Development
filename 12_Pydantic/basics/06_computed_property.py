from pydantic import BaseModel, computed_field

class Student(BaseModel):
    first_name: str
    last_name: str
    marks : list[int]

    @computed_field
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"
    
    @computed_field
    @property
    def total_marks(self) -> int:
        return sum(self.marks)
    
    @computed_field
    @property
    def average_marks(self) -> float:
        return sum(self.marks) / len(self.marks) if self.marks else 0.0
    

student_data = {
    "first_name": "John",
    "last_name": "Doe",
    "marks": [85, 90, 78, 92]
}

student = Student(**student_data)

print(f"Full Name: {student.full_name}")
print(f"Total Marks: {student.total_marks}")
print(f"Average Marks: {student.average_marks}")