import asyncio
import json
from functools_caching import get_factorial

async def test_main_flow():
    """Test the same flow as main.py"""
    num = 1000
    result = await get_factorial(num)
    
    print(f"Result type: {type(result)}")
    print(f"Result is None: {result is None}")
    print(f"Result digits: {len(str(result))}")
    
    # Test JSON serialization (FastAPI uses this)
    response_data = {"param": num, "result": result}
    
    try:
        json_str = json.dumps(response_data)
        print(f"\nJSON serialization: SUCCESS")
        print(f"JSON string length: {len(json_str)}")
        
        # Test deserialization
        parsed = json.loads(json_str)
        print(f"Deserialization: SUCCESS")
        print(f"Parsed result is None: {parsed['result'] is None}")
        print(f"Parsed result digits: {len(str(parsed['result']))}")
        
    except Exception as e:
        print(f"\nJSON serialization FAILED: {e}")
    
    return response_data

if __name__ == "__main__":
    result = asyncio.run(test_main_flow())
    print(result)
    print(f"\nFinal return value result is None: {result['result'] is None}")
