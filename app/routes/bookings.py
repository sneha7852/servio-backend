from fastapi import APIRouter, HTTPException, Header
from app.database import supabase
from app.models.schemas import BookingCreate
from typing import Optional
import uuid
from datetime import datetime

router = APIRouter(prefix="/bookings", tags=["Bookings"])

COMMISSION = 0.15

@router.post("/")
async def create_booking(
    booking: BookingCreate,
    user_id: str = Header(...)
):
    commission = int(booking.total_amount * COMMISSION)
    data = {
        "id": str(uuid.uuid4()),
        "customer_id": user_id,
        "provider_id": booking.provider_id,
        "category_id": booking.category_id,
        "services": booking.services,
        "scheduled_time": booking.scheduled_time,
        "address": booking.address,
        "total_amount": booking.total_amount,
        "commission": commission,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }
    result = supabase.table("bookings").insert(data).execute()
    if not result.data:
        raise HTTPException(status_code=400, detail="Booking failed")
    return {
        "message": "Booking created!",
        "booking": result.data[0],
        "your_commission": commission
    }

@router.get("/customer/{customer_id}")
async def get_my_bookings(customer_id: str):
    result = supabase.table("bookings")\
        .select("*").eq("customer_id", customer_id)\
        .order("created_at", desc=True).execute()
    return {"bookings": result.data}

@router.get("/{booking_id}")
async def get_booking(booking_id: str):
    result = supabase.table("bookings")\
        .select("*").eq("id", booking_id).single().execute()
    return result.data

@router.patch("/{booking_id}/status")
async def update_status(booking_id: str, status: str):
    valid = ["pending","confirmed","ongoing","completed","cancelled"]
    if status not in valid:
        raise HTTPException(status_code=400, detail="Invalid status")
    result = supabase.table("bookings")\
        .update({"status": status}).eq("id", booking_id).execute()
    return {"message": "Updated", "data": result.data}