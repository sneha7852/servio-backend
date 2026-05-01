from fastapi import APIRouter, HTTPException
from app.database import supabase
import random

router = APIRouter(prefix="/auth", tags=["Auth"])

otp_store = {}

@router.post("/send-otp")
async def send_otp(phone: str):
    otp = str(random.randint(100000, 999999))
    otp_store[phone] = otp
    print(f"OTP for {phone}: {otp}")
    return {
        "message": "OTP sent",
        "phone": phone,
        "otp_for_testing": otp
    }

@router.post("/verify-otp")
async def verify_otp(phone: str, otp: str, name: str = "User"):
    stored = otp_store.get(phone)
    if not stored or stored != otp:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    existing = supabase.table("profiles")\
        .select("*").eq("phone", phone).execute()

    if existing.data:
        user = existing.data[0]
        is_new = False
    else:
        result = supabase.table("profiles")\
            .insert({"phone": phone, "name": name, "role": "customer"})\
            .execute()
        user = result.data[0] if result.data else {}
        is_new = True

    del otp_store[phone]
    return {"message": "Login successful", "user": user, "is_new_user": is_new}