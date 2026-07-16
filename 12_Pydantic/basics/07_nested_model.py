from pydantic import BaseModel

class Address(BaseModel):
    street: str
    area: str
    postal_code: str


class User(BaseModel):
    name: str
    age: int
    address : Address


address = Address( street= "George Street", area="Hyderabad", postal_code ="200234")
user = User(name ="Bhuvan", age =34, address = address)

print(user)