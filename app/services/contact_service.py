from app.core.supabase import supabase

def create_contact(data):
    res = supabase.table("contacts").insert(data).execute()
    return res.data

def get_contacts():
    res = supabase.table("contacts").select("*").execute()
    return res.data

def get_contact_by_id(contact_id: str):
    res = supabase.table("contacts").select("*").eq("id", contact_id).execute()
    return res.data

def update_contact(contact_id: str, data: dict):
    res = supabase.table("contacts") \
        .update(data) \
        .eq("id", contact_id) \
        .execute()

    return res.data

def delete_contact(contact_id: str):
    res = supabase.table("contacts") \
        .delete() \
        .eq("id", contact_id) \
        .execute()

    return {"message": "Contact deleted"}