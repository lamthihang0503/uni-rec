from fastapi import FastAPI
from src.api import recommendations

# 1. Khởi tạo app
app = FastAPI(
    title="University Recommendation System API",
    version="1.0"
)

# 2. Gắn router vào app chính
app.include_router(recommendations.router)

# 3. Endpoint gốc để kiểm tra
@app.get("/")
def read_root():
    return {"status": "API is running"}

# Lenh chay app: uvicorn main:app --reload