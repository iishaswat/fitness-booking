from pydantic import BaseModel, EmailStr, ConfigDict, Field
from datetime import datetime


# ---------- USERS ----------

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


# ---------- FITNESS CLASS ----------

class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int


class ClassResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    dateTime: datetime = Field(alias="date_time")
    instructor: str
    availableSlots: int = Field(alias="available_slots")


# ---------- BOOKINGS ----------

class BookingCreate(BaseModel):
    class_id: int


class BookingResponse(BaseModel):
    id: int
    class_name: str
    dateTime: datetime
    instructor: str

class BookingCreate(BaseModel):
    class_id: int


class BookingResponse(BaseModel):
    id: int
    class_name: str
    dateTime: datetime
    instructor: str

    model_config = ConfigDict(from_attributes=True)