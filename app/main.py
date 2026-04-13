from fastapi import FastAPI
from app.api.v1 import auth, users,accounts 

app = FastAPI()

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(accounts.router)