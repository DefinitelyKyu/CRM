from app.core.supabase import supabase

def get_opportunities():
    return supabase.table("deals").select("*").execute().data

def create_opportunity(data):
    return supabase.table("deals").insert(data).execute().data

def update_opportunity(id: str, data: dict):
    return supabase.table("deals") \
        .update(data) \
        .eq("id", id) \
        .execute().data