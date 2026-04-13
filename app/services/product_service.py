from app.core.supabase import supabase

def get_products():
    return supabase.table("products").select("*").execute().data

def create_product(data):
    return supabase.table("products").insert(data).execute().data