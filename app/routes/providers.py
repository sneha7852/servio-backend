from fastapi import APIRouter
from app.database import supabase
from typing import Optional

router = APIRouter(prefix="/providers", tags=["Providers"])

@router.get("/")
async def get_providers(
    category: Optional[str] = None,
    city: str = "Bangalore",
    available: bool = True
):
    query = supabase.table("providers").select("*")
    if available:
        query = query.eq("is_available", True)
    if city:
        query = query.eq("city", city)
    if category:
        query = query.contains("skills", [category])

    result = query.order("rating", desc=True).execute()
    return {"providers": result.data, "count": len(result.data)}

@router.get("/{provider_id}")
async def get_provider(provider_id: str):
    result = supabase.table("providers")\
        .select("*").eq("id", provider_id).single().execute()
    return result.data

@router.get("/{provider_id}/reviews")
async def get_reviews(provider_id: str):
    result = supabase.table("reviews")\
        .select("*").eq("provider_id", provider_id)\
        .order("created_at", desc=True).execute()
    return {"reviews": result.data}