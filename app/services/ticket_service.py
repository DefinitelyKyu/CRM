from app.core.supabase import supabase

def get_tickets():
    return supabase.table("tickets").select("*").execute().data

def create_ticket(data):
    return supabase.table("tickets").insert(data).execute().data

def get_messages(ticket_id: str):
    return supabase.table("ticket_messages") \
        .select("*") \
        .eq("ticket_id", ticket_id) \
        .execute().data

def create_message(ticket_id: str, data):
    data["ticket_id"] = ticket_id
    return supabase.table("ticket_messages").insert(data).execute().data