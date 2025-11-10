from fastapi import FastAPI, Response
from fastapi.responses import Response as FastAPIResponse
import hashlib
import json

app = FastAPI()

@app.get("/products/{product_id}")
async def get_product(product_id: int, response: Response):
    """Product data that changes infrequently"""
    product = {
        "id": product_id,
        "name": "Widget",
        "price": 19.99
    }

    # Cache in browser for 1 hour (3600 seconds)
    response.headers["Cache-Control"] = "public, max-age=3600"

    return product

@app.get("/users/{user_id}")
async def get_user(user_id: int, response: FastAPIResponse):
    """User data with ETag support"""
    user_data = {
        "id": user_id,
        "username": "johndoe",
        "email": "johndoe@example.com"
    }

    # Create ETag based on user data
    data_str = json.dumps(user_data, sort_keys=True)
    etag = f'"{hashlib.md5(data_str.encode()).hexdigest()}"'

    # Check if client has the latest version
    client_etag = response.headers.get("If-None-Match")
    if client_etag == etag:
        response.status_code = 304  # Not Modified
        return FastAPIResponse(
            status_code=304, headers={"ETag": etag}
        )

    # Data changed or no ETag, send full response
    return FastAPIResponse(
        content=json.dumps(user_data),
        media_type="application/json",
        headers={
            "ETag": etag,
            "Cache-Control": "public, max-age=3600"
        }
    )