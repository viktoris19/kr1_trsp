from fastapi import FastAPI 
from models import User

app = FastAPI()

user = User(name="Виктория Осипова",id = 25)

@app.get("/users")
def get_user():
    return user