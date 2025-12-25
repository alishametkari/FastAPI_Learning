from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Numbers(BaseModel):
    num1: int
    num2: int

@router.post("/multiply")
def multiply_numbers(numbers: Numbers):
    return {"multiply": numbers.num1 * numbers.num2}