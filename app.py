# app.py
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import APIKeyHeader
import requests

app = FastAPI()

api_keys = [
    "WzIsImhhbWVkIEhhd2FyaSJd"
]

api_key_header = APIKeyHeader(name="x-api-key", auto_error=False)

async def get_api_key(x_api_key: str = Depends(api_key_header)):
    if x_api_key in api_keys:
        return x_api_key
    raise HTTPException(status_code=403, detail="Could not validate credentials")

# Updated endpoint for lookup by name (prepend "STE " to primary_name)
@app.post("/lookup")
async def company_lookup(primary_name: str, country_code: str, api_key: str = Depends(get_api_key)):
    url = "https://api.service.dnb.com/companyLookup/lookupInfoByName"
    
    # Prepend "STE " to the primary_name
    modified_primary_name = f"STE {primary_name}"
    
    payload = {
        "primaryName": modified_primary_name,
        "countryCode": country_code
    }
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "insomnia/2023.5.8"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # Raise an error for bad status codes
        return {"response": response.json()}  # Assuming the response is JSON; adjust if needed
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

# Endpoint for lookup by registration number (unchanged)
@app.post("/lookup_reg")
async def company_lookup_reg(reg_num: str, country_code: str = "TN", api_key: str = Depends(get_api_key)):
    url = "https://api.service.dnb.com/companyLookup/lookupInfoByRegNumber"
    
    payload = {
        "regNum": reg_num,
        "countryCode": country_code
    }
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "insomnia/2023.5.8"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # Raise an error for bad status codes
        return {"response": response.json()}  # Assuming the response is JSON; adjust if needed
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))