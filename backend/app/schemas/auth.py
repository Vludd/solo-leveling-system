from fastapi import Form
from pydantic import Field
from app.schemas import BaseConfig


class Register(BaseConfig):
    username: str = Field(..., min_length=2, max_length=50, examples=["YourBunnyWrote123"])
    email: str = Field(max_length=255, examples=["urbunnywrote@example.com"])
    password: str = Field(..., min_length=8, max_length=64, examples=["U6u2nyWr0te!"])
    password_verify: str = Field(..., min_length=8, max_length=64, examples=["U6u2nyWr0te!"])
