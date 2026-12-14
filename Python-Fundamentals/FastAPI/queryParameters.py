# Query parameters are values passed after a ? symbol in a URL

from fastapi import FastAPI

app= FastAPI()

@app.get("/products")

def get_products(category:str, price:int):
    return{
        "category": category,
        "price": price
    }

