from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from calculator import divide

app = FastAPI(title="Backend App 4 - Division")


class CalculationRequest(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"service": "division", "status": "healthy"}


@app.post("/calculate")
def calculate(data: CalculationRequest) -> dict[str, int | float | str]:
    try:
        result = divide(data.a, data.b)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return {
        "service": "division",
        "operation": "divide",
        "result": result,
    }
