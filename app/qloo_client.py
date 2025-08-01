import requests
import os
from dotenv import load_dotenv
load_dotenv()
QLOO_API_URL=os.getenv("QLOO_API_URL")
QLOO_API_KEY=os.getenv("QLOO_API_KEY")
HEADERS={
        "x-api-key":QLOO_API_KEY,
        "accept":"application/json"
    }
def get_insights_by_tag(tag="music.pop",entity_type="urn:entity:artist"):
    url=f"{QLOO_API_URL}/v2/insights"
    params={
        "filter.type":entity_type,
        "signal.interests.tags":tag
    }
    response=requests.get(url,headers=HEADERS,params=params)
    return response.json()
def search_entity(query,types="music"):
    url=f"{QLOO_API_URL}/search"
    params={
        "query":query,
        #"types":types
    }
    response=requests.get(url,headers=HEADERS,params=params)
    print("Qloo Response:",response.status_code,response.text)
    return response.json()