from ollama import Client
from fastapi import FastAPI,Body
from fastapi import HTTPException
from ollama import ResponseError

app = FastAPI()

client = Client(
    host= "http://localhost:11434/"
)

@app.post("/ask")
def chat(message : str = Body(..., description="The message")):
    try:
        response = client.chat(
            model= "qwen2:4b",
            messages=[
                {
                    "role": "user", 
                    "content": message
                }
            ])

        return {
            "BOT" : response.message.content
        }
    except ResponseError as e:
        raise HTTPException (
            status_code= 404,
            detail= str(e)
        )