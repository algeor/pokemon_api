from fastapi import FastAPI

app = FastAPI(title="Pokemon API Phase 0")

@app.get("/")
def read_root():
    return {"message": "Pokemon API mini is running"}