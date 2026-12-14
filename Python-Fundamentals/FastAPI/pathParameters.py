
from fastapi import FastAPI

app = FastAPI()

users = {
    "id": 1,
    "name": "Nisha",
    "age": 20
}

@app.get("/users")
def show_users():
    return users


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id
    }
