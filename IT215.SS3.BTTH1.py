from lib import books
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Library API",
    description="API quản lý sách thư viện",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def get_health():
    return {"message": "Library API is running"}


@app.get("/books")
def get_books():
    return {
        "status": "success",
        "message": "Get books successfully",
        "data": books
    }