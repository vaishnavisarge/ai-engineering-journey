#HTTP Exception is a class provided by FastAPI that allows you to stop execution
# of an API endpoint and return an HTTP error response to client

from fastapi import FastAPI, HTTPException

app= FastAPI()

users={
    1:{"name":"Rahul", "age":22},
    2:{"name":"Amit", "age":25},
    3:{"name":"Priya", "age":24},

}

@app.get("/users/{user_id}")

def get_user(user_id:int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return users[user_id]