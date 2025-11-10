import asyncio


# Manual cache dictionary for async functions
_factorial_cache = {}

async def get_factorial(n: int):
    # Check if result is in cache
    if n in _factorial_cache:
        return _factorial_cache[n]
    
    # Use iterative approach to avoid recursion depth limit
    # await asyncio.sleep(2)
    
    # Find the highest cached value less than or equal to n
    start_value = 1
    start_index = 1
    
    for i in range(n, 0, -1):
        if i in _factorial_cache:
            start_value = _factorial_cache[i]
            start_index = i + 1
            break
    
    result = start_value
    for i in range(start_index, n + 1):
        result *= i
        # Cache intermediate values for efficiency
        _factorial_cache[i] = result
    
    return result