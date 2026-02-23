from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")

def get_file():
    return FileResponse("index.html")