from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Login(BaseModel):
    username: str
    password: str

@app.get("/status")
async def status():
    return {"status": "ok"}

@app.post("/login")
async def login(login: Login):
    if login.username != "philipp" or login.password != "1234":
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"login": "ok"}