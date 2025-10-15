import os
from datetime import datetime, timezone

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse

load_dotenv()

MY_EMAIL = os.getenv("EMAIL")
MY_NAME = os.getenv("NAME")
MY_STACK = os.getenv("STACK")
CAT_FACTS_API = os.getenv("CAT_FACTS_API")
API_TIMEOUT_SECS = 5

app = FastAPI(
    title="Dynamic Profile API",
    description="An API that returns a dynamic profile with a random cat fact.",
)

client = httpx.AsyncClient()


async def fetch_cat_fact():
    """
    Fetch a random cat fact from the external API.
    """
    try:
        response = await client.get(CAT_FACTS_API)
        response.raise_for_status()
        data = response.json()
        return data.get("fact", "No cat fact found.")
    except httpx.HTTPError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e)
        )
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail=f"Request to cat facts API timed out after {API_TIMEOUT_SECS} seconds.",
        )
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)
        )


@app.get(
    "/me",
    summary="Get my dynamic profile",
    response_description="A JSON object containing my profile and a random cat fact.",
)
async def get_profile():
    """
    Get my dynamic profile including a random cat fact
    Additionally the timestamp in UTC
    """
    try:
        cat_fact = await fetch_cat_fact()
        timestamp_utc = datetime.now(timezone.utc).isoformat()
        timestamp = timestamp_utc.replace("+00:00", "Z")
        profile = {
            "status": "success",
            "user": {
                "email": MY_EMAIL,
                "name": MY_NAME,
                "stack": MY_STACK,
            },
            "timestamp": timestamp,
            "fact": cat_fact,
        }
        return JSONResponse(content=profile)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)
        )


@app.on_event("shutdown")
async def shutdown_event():
    """
    Close the HTTP client on application shutdown
    """
    await client.aclose()
