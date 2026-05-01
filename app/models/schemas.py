from pydantic import BaseModel
from typing import Optional, List

class BookingCreate(BaseModel):
    provider_id: str
    category_id: str
    services: List[str]
    scheduled_time: str
    address: str
    total_amount: int

class ReviewCreate(BaseModel):
    booking_id: str
    provider_id: str
    rating: int
    comment: Optional[str] = None

class OTPVerify(BaseModel):
    phone: str
    otp: str
    name: Optional[str] = None