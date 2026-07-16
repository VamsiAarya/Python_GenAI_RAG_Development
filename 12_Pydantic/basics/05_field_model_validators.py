from pydantic import BaseModel, field_validator, model_validator

class User(BaseModel):
    username: str
    password: str
    confirm_password: str

    @field_validator("username")
    def username_must_not_be_empty(cls, v):
        if not v:
            raise ValueError("Username must not be empty")
        return v

    @field_validator("password")
    def password_must_be_strong(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")
        return v

    @model_validator(mode="before")
    def check_username_and_password(cls, values):
        username = values.get("username")
        password = values.get("password")
        if username and password and username == password:
            raise ValueError("Username and password must not be the same")
        return values
    
    @model_validator(mode="after")
    def check_password_confirmation(cls, values):
        password = values.get("password")
        confirm_password = values.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise ValueError("Password and confirm password must match")
        return values