from fastapi import FastAPI
from pydantic import BaseModel

from calculator import add

app = FastAPI(title="Backend App 1 - Addition")


class CalculationRequest(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"service": "addition", "status": "healthy"}


@app.post("/calculate")
def calculate(data: CalculationRequest) -> dict[str, int | float | str]:
    return {
        "service": "addition",
        "operation": "add",
        "result": add(data.a, data.b),
    }
