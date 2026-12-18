from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6, max_length=64)


class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = {"from_attributes": True}


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class SkillOut(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}


class UserSkillCreate(BaseModel):
    skill_name: str = Field(min_length=2, max_length=100)
    type: Literal["teach", "learn"]


class UserSkillOut(BaseModel):
    id: int
    type: str
    skill: SkillOut

    model_config = {"from_attributes": True}


class MatchOut(BaseModel):
    user: UserOut
    they_can_teach_you: list[str]
    you_can_teach_them: list[str]
    perfect_match: bool

from datetime import datetime


class BookingCreate(BaseModel):
    receiver_id: int
    skill_name: str = Field(min_length=2, max_length=100)
    scheduled_at: datetime


class BookingStatusUpdate(BaseModel):
    status: Literal["accepted", "rejected"]


class BookingOut(BaseModel):
    id: int
    skill_name: str
    scheduled_at: datetime
    status: str
    requester: UserOut
    receiver: UserOut

    model_config = {"from_attributes": True}