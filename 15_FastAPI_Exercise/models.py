from pydantic import BaseModel

class Translate(BaseModel):
    text_to_translate : str
    target_language: str


class Chat(BaseModel):
    question : str
    output: str
    model: str

