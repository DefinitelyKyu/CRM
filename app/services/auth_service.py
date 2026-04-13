from app.core.supabase import supabase


def signup_user(data):
    res = supabase.auth.sign_up({
        "email": data.email,
        "password": data.password,
        "options": {
            "data": {
                "name": data.name
            }
        }
    })

    print(res)

    user = res.user
    session = res.session

    return {
        "supabase" :{
        "user": {
            "id": user.id,
            "email": user.email,
            "name": user.user_metadata.get("name"),
            "role": "agent"   
        },
        "session": {
            "access_token": session.access_token,
            "refresh_token": session.refresh_token,
            "expires_in": session.expires_in
        }}
    }


def signin_user(data):
    res = supabase.auth.sign_in_with_password({
        "email": data.email,
        "password": data.password
    })

    user = res.user
    session = res.session

    return {
        "user": {
            "id": user.id,
            "email": user.email,
            "name": user.user_metadata.get("name"),
            "role": user.user_metadata.get("role", "agent")  # default agent
        },
        "session": {
            "access_token": session.access_token,
            "refresh_token": session.refresh_token,
            "expires_in": session.expires_in
        }
    }

def get_current_user(token: str):
    res = supabase.auth.get_user(token)
    return res.user