# sometimes you don't want client every parameter.
# a user might want to search for products by category, but price is optional.

from fastapi import FastAPI

app= FastAPI()

@app.get("/products")

def get_products(category:str, price:int=None):
    return {
        "category": category,
        "price": price
    }
