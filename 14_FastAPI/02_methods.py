from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# user_id appears in the route path (/users/{user_id}),
# so FastAPI treats it as a path parameter.
#
# FastAPI validates and converts the value to the declared type (int).
#
# Example:
# GET /users/101  -> user_id = 101 (int)
#
# If conversion fails (e.g. /users/abc),
# FastAPI returns a 422 Unprocessable Entity response.

@app.get("/users/{user_id}")
def read_user(user_id: int):
    return {"user_id": user_id}

# is_active_user is NOT part of the route path.
#
# Since it is a simple Python type (bool)
# and not a Pydantic model,
# FastAPI automatically treats it as a query parameter.
#
# Example:
# GET /users?is_active_user=true
@app.get("/users")
def read_users_queryParams(is_active_user : bool):
    return {"is_active_user" : is_active_user}


#The below is 


class User(BaseModel):
    name: str
    age: int
    phone: str


@app.post("/users")
def create_user(user: User):

    return {
        "UserName" : user.name,
        "User Age" : user.age,
        "User's Mobile": user.phone
    }
