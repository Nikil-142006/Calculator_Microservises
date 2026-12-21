from fastapi import FastAPI
from pydantic import BaseModel

from calculator import subtract

app = FastAPI(title="Backend App 2 - Subtraction")


class CalculationRequest(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"service": "subtraction", "status": "healthy"}


@app.post("/calculate")
def calculate(data: CalculationRequest) -> dict[str, int | float | str]:
    return {
        "service": "subtraction",
        "operation": "subtract",
        "result": subtract(data.a, data.b),
    }
