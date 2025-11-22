# Pokémon API Mini

A tiny FastAPI project that will grow into a Pokémon API wrapper.

------------------------------------------------------------------------

## Setup

### 1. Create & activate virtual environment

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## Run the API

``` bash
uvicorn app.main:app --reload
```

Then open:

-   http://localhost:8000 → API root\
-   http://localhost:8000/docs → Swagger UI documentation

------------------------------------------------------------------------

## Project Structure

``` mermaid
graph TD
    A[pokemon-api-mini/] --> B[app/]
    B --> C[main.py]
    A --> D[tests/]
    A --> E[requirements.txt]
    A --> F[README.md]
```
