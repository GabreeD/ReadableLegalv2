from fastapi import FastAPI
import requests
from config.config import API_KEY

app = FastAPI()
BASE_URL = "https://api.legiscan.com/"

def call_legiscan_api(operation: str, **params):
    try:
        query = {
            "key": API_KEY,
            "op": operation,
            **params
        }
        response = requests.get(BASE_URL, params=query)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"FastAPI err:{e}")

@app.get("/")
def root():
    return {"message": "FastAPI is working"}