from app.core.supabase import supabase

def get_quotes():
    return supabase.table("quotes").select("*").execute().data

def create_quote(data):
    return supabase.table("quotes").insert(data).execute().data