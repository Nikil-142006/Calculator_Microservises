import os
from typing import Literal

import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Backend App 5 - Main Calculator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

SERVICE_URLS = {
    "add": os.environ.get(
        "ADDITION_SERVICE_URL",
        "http://127.0.0.1:8001/calculate",
    ),
    "subtract": os.environ.get(
        "SUBTRACTION_SERVICE_URL",
        "http://127.0.0.1:8002/calculate",
    ),
    "multiply": os.environ.get(
        "MULTIPLICATION_SERVICE_URL",
        "http://127.0.0.1:8003/calculate",
    ),
    "divide": os.environ.get(
        "DIVISION_SERVICE_URL",
        "http://127.0.0.1:8004/calculate",
    ),
}


class CalculationRequest(BaseModel):
    a: int
    b: int


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"service": "main", "status": "healthy"}


@app.post("/calculate/{operation}")
def calculate(
    operation: Literal["add", "subtract", "multiply", "divide"],
    data: CalculationRequest,
) -> dict[str, int | float | str]:
    service_url = SERVICE_URLS[operation]

    try:
        response = requests.post(
            service_url,
            json=data.model_dump(),
            timeout=5,
        )
        response.raise_for_status()
    except requests.HTTPError as exc:
        upstream_response = exc.response
        if upstream_response is None:
            raise HTTPException(
                status_code=502,
                detail=f"The {operation} service returned an error.",
            ) from exc
        detail = upstream_response.json().get(
            "detail",
            f"The {operation} service returned an error.",
        )
        raise HTTPException(
            status_code=upstream_response.status_code,
            detail=detail,
        ) from exc
    except requests.RequestException as exc:
        raise HTTPException(
            status_code=502,
            detail=f"The {operation} service did not complete the request.",
        ) from exc

    return response.json()
