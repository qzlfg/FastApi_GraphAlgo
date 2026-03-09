from fastapi import FastAPI
import sys

app = FastAPI()

@app.get("/")
async def root():
    return {
        "message": "GraphAlgo API is running",
        "python_version": sys.version
    }