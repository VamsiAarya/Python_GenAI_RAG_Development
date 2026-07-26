from fastapi import FastAPI,Body
from models import Translate
from models import Chat
from dotenv import load_dotenv
import os
import llm
from fastapi import HTTPException

load_dotenv()
app = FastAPI()


@app.get("/healthcheck")
def health_check():
    modelName = os.getenv("model")
    print(f"Model Used: {modelName}")
    return {
        "status" : "OK",
        "Model:" : modelName,
    }


@app.post("/translate")
def translate(translate : Translate):

    try:

        response_message = llm.translate_model(translate.text_to_translate, translate.target_language)

        return {
            "Translated text" : response_message
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

