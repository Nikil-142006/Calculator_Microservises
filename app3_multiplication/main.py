from fastapi import FastAPI
from pydantic import BaseModel

from calculator import multiply

app = FastAPI(title="Backend App 3 - Multiplication")


class CalculationRequest(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"service": "multiplication", "status": "healthy"}


@app.post("/calculate")
def calculate(data: CalculationRequest) -> dict[str, int | float | str]:
    return {
        "service": "multiplication",
        "operation": "multiply",
        "result": multiply(data.a, data.b),
    }
