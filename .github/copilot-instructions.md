# FastAPI Caching Example - AI Agent Instructions

## Project Overview
A FastAPI application demonstrating two caching strategies:
1. **Disk-based caching** (`decorators.py`) - Uses `diskcache` for persistent caching across restarts
2. **In-memory caching** (`functools_caching.py`) - Manual dictionary cache for async functions

**Key architectural decision**: Standard `@lru_cache` CANNOT be used with async functions because it caches coroutine objects that can only be awaited once. This project implements a custom in-memory cache for async operations.

## Critical Patterns

### Async Function Caching
- **Never use `@lru_cache` with async functions** - it causes `RuntimeError: cannot reuse already awaited coroutine`
- Use manual dictionary caching instead (see `functools_caching.py`)
- The factorial implementation uses **iterative approach** (not recursive) to avoid Python's recursion limit for large values (e.g., factorial(10000))

### Large Integer Handling
- **Always return large integers as strings in API responses** (see `main.py` line 23)
- Prevents JSON serialization issues and JavaScript number precision loss (JS can't handle integers > 2^53-1)
- Example: `return {"result": str(result), "digits": len(str(result))}`

### Two-Tier Caching Strategy
- **Sync endpoints** (`@app.post("/data")`) → Use `@cache_decorator` with diskcache
- **Async endpoints** (`@app.get("/factorial/{num}")`) → Use in-memory `_factorial_cache` dict
- Disk cache persists to `cache_dir/` directory; clear via `/clear-cache` endpoint

## Development Commands

### Using uv (Recommended - 10-100x faster than pip)
```powershell
uv sync                              # Install dependencies
uv run uvicorn main:app --reload    # Run dev server
uv run python test_main.py          # Run test scripts
uv run pytest                        # Run pytest (if installed)
uv add package-name                  # Add new dependency
```

### Using traditional venv
```powershell
.venv/Scripts/python.exe main.py
.venv/Scripts/python.exe -m pytest
```

## Testing Guidelines
- Test files include pytest decorators but gracefully handle missing pytest (`test_functools_caching.py`)
- For large factorial tests, always verify the result is **not None** and include digit count validation
- Example: `assert len(str(result)) == 2568` for factorial(1000)

## Common Pitfalls
1. **Don't mix sync/async decorators** - `@cache_decorator` is sync-only, won't work on async functions
2. **Recursion limits** - Use iterative algorithms for functions that may recurse deeply
3. **Cache invalidation** - Disk cache needs explicit clearing; in-memory cache persists only during process lifetime
4. **Import structure** - `decorators.py` exports both `cache_decorator` AND the `cache` object for manual operations

## Project Structure
- `main.py` - FastAPI app with endpoints
- `decorators.py` - Disk-based cache decorator for sync functions
- `functools_caching.py` - Manual async-safe caching implementation
- `pyproject.toml` - Modern Python project config (uv-compatible)
- `cache_dir/` - Persistent disk cache storage (gitignored)

## Environment
- Python 3.11+ required (specified in `.python-version`)
- Windows PowerShell environment
- Uses `uv` for fast dependency management (see `UV_MIGRATION.md` for setup)
