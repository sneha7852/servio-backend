from fastapi import APIRouter
from app.database import supabase

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/dashboard")
async def dashboard():
    bookings = supabase.table("bookings").select("*").execute()
    providers = supabase.table("providers").select("*").execute()
    all_b = bookings.data or []
    total_commission = sum(b.get("commission", 0) for b in all_b)
    return {
        "total_bookings": len(all_b),
        "completed": len([b for b in all_b if b["status"]=="completed"]),
        "pending": len([b for b in all_b if b["status"]=="pending"]),
        "total_commission_earned": total_commission,
        "total_providers": len(providers.data or []),
    }

@router.get("/revenue")
async def revenue():
    result = supabase.table("bookings")\
        .select("commission,created_at")\
        .eq("status","completed").execute()
    total = sum(b.get("commission",0) for b in (result.data or []))
    return {"total_revenue": total, "bookings": result.data}