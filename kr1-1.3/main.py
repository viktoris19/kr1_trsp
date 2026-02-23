from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Number(BaseModel):
    num1: int
    num2: int

@app.post("/calculate")

def calculate_number(num: Number):
    print(f"num1: {num.num1}, num2: {num.num2}")
    result = num.num1 + num.num2
    return {"result" : result}