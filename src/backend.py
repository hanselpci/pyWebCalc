from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Calculator API")

# 允许跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/api/add")
async def add_numbers(numbers: Numbers):
    """计算两个数字的和"""
    result = numbers.num1 + numbers.num2
    return {
        "status": "success",
        "result": result,
        "operation": f"{numbers.num1} + {numbers.num2}"
    }

@app.get("/api/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
