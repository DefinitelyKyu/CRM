from app.core.supabase import supabase

def get_users():
    res = supabase.table("users").select("*").execute()

    users = []
    for u in res.data:
        users.append({
            "id": u.get("id"),
            "email": u.get("email"),
            "name": u.get("name"),
            "role": u.get("role", "agent")  # default
        })

    return users