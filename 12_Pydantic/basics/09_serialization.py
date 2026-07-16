from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    country: str



class User(BaseModel):
    user_id: int
    username: str
    email: str
    tags: Optional[List["User"]] = None
    created_at: datetime
    address: Address

    model_config = {
        "json_encoders": {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")
        }
    }



user = User(
    user_id=1,
    username="john_doe",
    email="john.doe@example.com",
    created_at=datetime.now(),
    address=Address(
        street="123 Main St",
        city="Anytown",
        state="CA",
        zip_code="12345",
        country="USA"
    )
)

print(user)
print("=" * 50)

user_dict = user.model_dump()
print(user_dict)
print("=" * 50)

user_json = user.model_dump_json()
print(user_json)