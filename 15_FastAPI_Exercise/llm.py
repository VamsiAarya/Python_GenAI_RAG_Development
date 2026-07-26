import config
from fastapi import HTTPException
import os

client = config.get_client(os.getenv("host"))

def translate_model(text : str, language: str):
    try:
        prompt = f"Translate the given text : {text}, into {language}."
        response = client.chat(
            model= os.getenv("model"),
            messages= [
                {
                    "role" : "system",
                    "content" : "Consider yourself as a linguistic expert who knows most of the languages on earth."
                },
                {
                    "role": "user",
                    "content" : prompt
                }
            ]
        )

        return response.message.content
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


