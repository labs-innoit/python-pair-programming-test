"""
FastAPI Exercise Project
Implement the 3 endpoints described in README.md
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Book API",
    description="A simple book management API",
    version="1.0.0"
)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
