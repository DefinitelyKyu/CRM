from app.core.supabase import supabase

def get_campaigns():
    return supabase.table("campaigns").select("*").execute().data

def create_campaign(data):
    return supabase.table("campaigns").insert(data).execute().data

def add_member(campaign_id: str, contact_id: str):
    return supabase.table("campaign_members").insert({
        "campaign_id": campaign_id,
        "contact_id": contact_id
    }).execute().data