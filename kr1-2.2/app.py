from fastapi import FastAPI, HTTPException
from models import *
from pydantic import BaseModel, field_validator

app = FastAPI()

feedbacks = []

user = User(name="Виктория Осипова",age = 18)

@app.get("/")
def root():
    return {"message": "Сервер работает!"}

@app.post("/user")

def age_adult(user: User):
    is_adult = user.age >=18

    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

@app.post("/feedback")

def feedback_comment(feedback: Feedback):
    feedbacks.append(feedback)
    message = f"Feedback received. Thank you,{feedback.name}."
    return {"message": message}