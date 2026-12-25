from fastapi import FastAPI
from routers.document_routes import router

app=FastAPI()

app.include_router(router)

