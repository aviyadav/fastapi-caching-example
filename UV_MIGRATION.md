# Migration to uv - Instructions

## What was created:
1. **pyproject.toml** - Modern Python project configuration with dependencies
2. **.python-version** - Specifies Python 3.11 for the project

## Steps to migrate:

### 1. Install uv (if not already installed)
```powershell
# Install uv on Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Remove old virtual environment (optional but recommended)
```powershell
Remove-Item -Recurse -Force .venv
```

### 3. Create new environment and install dependencies with uv
```powershell
# Create virtual environment and install all dependencies
uv sync

# Or if you want to install without dev dependencies
uv sync --no-dev
```

### 4. Run your application
```powershell
# Run the FastAPI server
uv run uvicorn main:app --reload

# Run tests
uv run pytest

# Run Python scripts directly
uv run python test_main.py
```

### 5. Add new dependencies
```powershell
# Add a new package
uv add package-name

# Add a dev dependency
uv add --dev package-name
```

## Benefits of uv:
- **10-100x faster** than pip
- **Better dependency resolution**
- **Built-in virtual environment management**
- **Lock file for reproducible builds** (uv.lock)
- **Modern project management**

## Notes:
- The `requirements.txt` file can be kept for backwards compatibility
- `uv` will create a `uv.lock` file automatically (commit this to git)
- VS Code should automatically detect the new `.venv` created by uv
