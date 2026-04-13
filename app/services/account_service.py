from app.core.supabase import supabase
from fastapi import HTTPException

def get_accounts():
    res = supabase.table("accounts").select("*").execute()

    return res.data


def get_account_by_id(account_id: str):
    res = (
        supabase
        .table("accounts")
        .select("*")
        .eq("id", account_id)
        .single()
        .execute()
    )

    if not res.data:
        raise HTTPException(status_code=404, detail="Account not found")

    return res.data

def create_account(data, user_id: str):
    payload = {
        "name": data.name,
        "industry": data.industry,
        "email": data.email,
        "created_by": user_id
    }

    res = supabase.table("accounts").insert(payload).execute()

    if not res.data:
        raise HTTPException(status_code=400, detail="Create account failed")

    return res.data[0]

def update_account(account_id: str, data, user_id: str):
    payload = {
        "name": data.name,
        "industry": data.industry
    }

    res = (
        supabase
        .table("accounts")
        .update(payload)
        .eq("id", account_id)
        .eq("created_by", user_id)  # กันแก้ของคนอื่น
        .execute()
    )

    if not res.data:
        raise HTTPException(status_code=404, detail="Account not found")

    return res.data[0]

def delete_account(account_id: str, user_id: str):
    res = supabase.table("accounts") \
        .delete() \
        .eq("id", account_id) \
        .eq("user_id", user_id) \
        .execute()

    return {"message": "Account deleted"}