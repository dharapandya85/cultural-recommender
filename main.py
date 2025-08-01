from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# import requests
# import os
from app.qloo_client import get_insights_by_tag,search_entity
app=FastAPI()
# QLOO_API_URL=os.getenv("QLOO_API_URL")
# class RecommendationRequest(BaseModel):
#     category:str
#     input_items:list[str]
app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://127.0.0.1:5500"], #http://127.0.0.1:5500
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
)
@app.get("/recommend/{tag}")
def recommend(tag:str):
        return get_insights_by_tag(tag)
@app.get("/search")
def search(query:str):
        print("Received query:",query)
        result=search_entity(query)
        print("Sending back:",result)
        return result
    