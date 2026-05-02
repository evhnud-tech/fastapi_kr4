from __future__ import annotations

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.exceptions import RequestValidationError
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.errors import CustomExceptionA, CustomExceptionB
from app.models import Product
from app.schemas import CustomErrorResponse, UserIn, UserOut, ValidationErrorResponse, ValidationUser, ValidationUserResponse
from app.storage import next_user_id, reset_user_storage, users_db


app = FastAPI(title="FastAPI KR4")


@app.exception_handler(CustomExceptionA)
async def custom_exception_a_handler(_: Request, exc: CustomExceptionA) -> JSONResponse:
    print(f"CustomExceptionA: {exc.message}")
    payload = CustomErrorResponse(error={"code": exc.status_code, "message": exc.message})
    return JSONResponse(status_code=exc.status_code, content=payload.model_dump())


@app.exception_handler(CustomExceptionB)
async def custom_exception_b_handler(_: Request, exc: CustomExceptionB) -> JSONResponse:
    print(f"CustomExceptionB: {exc.message}")
    payload = CustomErrorResponse(error={"code": exc.status_code, "message": exc.message})
    return JSONResponse(status_code=exc.status_code, content=payload.model_dump())


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    payload = ValidationErrorResponse(detail="Request validation failed", errors=exc.errors())
    return JSONResponse(status_code=422, content=payload.model_dump())


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn) -> dict[str, int | str]:
    user_id = next_user_id()
    users_db[user_id] = user.model_dump()
    return {"id": user_id, **users_db[user_id]}


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int) -> dict[str, int | str]:
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **users_db[user_id]}


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int) -> Response:
    if users_db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)


@app.post("/validation/users", response_model=ValidationUserResponse)
def validate_user_payload(user: ValidationUser) -> dict[str, ValidationUser | str]:
    return {"message": "Payload is valid", "user": user}


@app.get("/custom-errors/a", response_model=CustomErrorResponse)
def trigger_custom_exception_a(enabled: bool = False) -> dict[str, dict[str, int | str]]:
    if not enabled:
        raise CustomExceptionA("Feature flag is disabled", 409)
    return {"error": {"code": 200, "message": "Feature is enabled"}}


@app.get("/custom-errors/b/{resource_id}", response_model=CustomErrorResponse)
def trigger_custom_exception_b(resource_id: int) -> dict[str, dict[str, int | str]]:
    if resource_id != 1:
        raise CustomExceptionB(f"Resource {resource_id} was not found", 404)
    return {"error": {"code": 200, "message": "Resource exists"}}


@app.get("/products")
def list_products(db: Session = Depends(get_db)) -> list[dict[str, object]]:
    products = db.query(Product).order_by(Product.id).all()
    return [
        {
            "id": product.id,
            "title": product.title,
            "price": product.price,
            "count": product.count,
            "description": product.description,
        }
        for product in products
    ]


@app.post("/dev/reset-users", include_in_schema=False)
def dev_reset_users() -> dict[str, str]:
    reset_user_storage()
    return {"status": "reset"}
