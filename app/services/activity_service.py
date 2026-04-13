from app.core.supabase import supabase

def create_activity(data):
    res = supabase.table("activities").insert(data).execute()
    return res.data

def update_activity(activity_id: str, data: dict):
    return supabase.table("activities") \
        .update(data) \
        .eq("id", activity_id) \
        .execute().data

def get_activities():
    return supabase.table("activities").select("*").execute().data

def delete_activity(activity_id: str):
    return supabase.table("activities") \
        .delete() \
        .eq("id", activity_id) \
        .execute().data