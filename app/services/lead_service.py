from app.core.supabase import supabase

def create_lead(data):
    res = supabase.table("leads").insert(data).execute()
    return res.data

def get_leads():
    res = supabase.table("leads").select("*").execute()
    return res.data

def get_lead_by_id(lead_id: str):
    res = supabase.table("leads").select("*").eq("id", lead_id).execute()
    return res.data

def update_lead(lead_id: str, data: dict):
    res = supabase.table("leads") \
        .update(data) \
        .eq("id", lead_id) \
        .execute()
    return res.data

def delete_lead(lead_id: str):
    res = supabase.table("leads") \
        .delete() \
        .eq("id", lead_id) \
        .execute()
    return {"message": "Lead deleted"}