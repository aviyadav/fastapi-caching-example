import asyncio
from functools_caching import get_factorial, _factorial_cache

try:
    import pytest
    PYTEST_AVAILABLE = True
except ImportError:
    PYTEST_AVAILABLE = False
    # Mock pytest decorator when not available
    class pytest:
        class mark:
            @staticmethod
            def asyncio(func):
                return func


@pytest.mark.asyncio
async def test_factorial_small_values():
    """Test factorial for small values"""
    assert await get_factorial(1) == 1
    assert await get_factorial(5) == 120
    assert await get_factorial(10) == 3628800


@pytest.mark.asyncio
async def test_factorial_1000():
    """Test factorial for 1000"""
    # Clear cache first
    _factorial_cache.clear()
    
    result = await get_factorial(1000)
    
    # Verify it's not None
    assert result is not None
    
    # Verify it's a positive integer
    assert isinstance(result, int)
    assert result > 0
    
    # Factorial of 1000 should have 2568 digits
    assert len(str(result)) == 2568
    
    print(f"\nFactorial of 1000 computed successfully!")
    print(f"Number of digits: {len(str(result))}")
    print(f"First 50 digits: {str(result)[:50]}...")
    print(f"Last 50 digits: ...{str(result)[-50:]}")


@pytest.mark.asyncio
async def test_factorial_caching():
    """Test that caching works correctly"""
    _factorial_cache.clear()
    
    # First call - should compute and cache
    result1 = await get_factorial(100)
    assert 100 in _factorial_cache
    
    # Second call - should use cache
    result2 = await get_factorial(100)
    assert result1 == result2
    
    # Higher value should use cached intermediate values
    result3 = await get_factorial(150)
    assert result3 is not None
    assert result3 > result1


@pytest.mark.asyncio
async def test_factorial_sequential():
    """Test computing factorials in sequence uses cache efficiently"""
    _factorial_cache.clear()
    
    await get_factorial(500)
    cache_size_500 = len(_factorial_cache)
    
    # Computing 1000 should reuse the cached values up to 500
    await get_factorial(1000)
    
    # Should have cached all values from 1 to 1000
    assert 1000 in _factorial_cache
    assert 500 in _factorial_cache
    assert len(_factorial_cache) == 1000


if __name__ == "__main__":
    # Run the test for factorial of 1000 directly
    async def main():
        print("Testing factorial of 1000...")
        _factorial_cache.clear()
        result = await get_factorial(1000)
        print(f"\n✓ Factorial of 1000 computed successfully!")
        print(f"  Result is not None: {result is not None}")
        print(f"  Number of digits: {len(str(result))}")
        print(f"  First 100 digits: {str(result)[:100]}...")
        print(f"  Last 50 digits: ...{str(result)[-50:]}")
        print(f"  Cached values: {len(_factorial_cache)}")
    
    asyncio.run(main())
