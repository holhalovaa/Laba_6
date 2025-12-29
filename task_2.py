from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Привет! Используйте /greet?name=ВашеИмя"}

@app.get("/greet")
def greet_user(name: Optional[str] = "Гость"):
    return {"message": f"Привет, {name}!"}

@app.get("/square")
def calculate_square(number: int):
    result = number * number
    return {"number": number, "square": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)