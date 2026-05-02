from fastapi import FastAPI
from pydantic import BaseModel
from detoxify import Detoxify

model = Detoxify('unbiased', device='cpu')

class Message(BaseModel):
    message: str 

app = FastAPI()

@app.post("/requests/")
async def detoxify_responce(message: Message):
    return model.predict([message.message])


