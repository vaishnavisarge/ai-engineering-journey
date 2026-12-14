from fastapi import FastAPI, Query
# from pydantic import BaseModel, Field

app= FastAPI()

@app.get("/products")

def get_products(
    price:int =Query(gt=0, lt=1000)
    ):
    return {
        "price" : price
    }



