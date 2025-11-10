from fastapi import FastAPI
from decorators import cache_decorator, cache
from functools_caching import get_factorial

app = FastAPI()


@app.post("/data")
@cache_decorator(expire=3600)
def get_data(body: dict):
    processed_data = body

    return processed_data

@app.get("/clear-cache")
def clear_cache():
    cache.clear()
    return {"message" : "Cach Invalidated"}

@app.get("/factorial/{num}")
async def compute(num: int):
    result = await get_factorial(num)
    # Convert to string to prevent JSON number precision issues with large integers
    return {"param": num, "result": str(result), "digits": len(str(result))}