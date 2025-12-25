from fastapi import FastAPI
import pandas as pd
import numpy as np
from pydantic import BaseModel
from math import factorial


app = FastAPI()

#GET API
@app.get("/")
def first_example():
    '''
    FG Example First Fast API Example 
    '''
    return {"My first Fast API example": "FastAPI"}


# Request body schema
class User(BaseModel):
    name: str
    age: int

# POST API
@app.post("/create-user")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "name": user.name,
        "age": user.age
    }

# sum of two numbers
class Numbers(BaseModel):
    num1: int
    num2: int

@app.post("/sum")
def sum_two_numbers(numbers: Numbers):
    return {
        "num1": numbers.num1,
        "num2": numbers.num2,
        "sum": numbers.num1 + numbers.num2
    }


@app.post("/factorial")
def factorial_of_a_number(num: int):
    return {
        "number": num,
        "factorial": factorial(num)
    }