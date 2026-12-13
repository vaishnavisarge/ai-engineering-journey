from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

#creates FastAPI application
app = FastAPI()

#define data structure

class Tea(BaseModel):
    id : int
    name: str
    origin : str

teas : List [Tea]=[]

#Decorators defining routes and msgs etc
@app.get("/")
def read_root():
    return {"message": "Welcome to my Page!"}


@app.get("/teas")
def get_teas():
    return teas


@app.post("/teas")
def add_tea(tea:Tea):
    teas.append(tea)
    return tea

@app.put("/teas/{tea_id}")
def updated_tea(tea_id:int,updated_tea:Tea):
    for index, tea in enumerate (teas):
        if tea.id==tea_id:
            teas[index]=updated_tea
            return updated_tea

    return {"error": "Tea is not found"}

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id:int):
    for index, tea in enumerate (teas):
        if tea.id==tea_id:
            deleted_item= teas.pop(index)
            return deleted_item
    return {"error": "Tea not found"}

