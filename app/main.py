from fastapi import FastAPI
from app.api.v1 import auth, users, accounts, contact, opportunity, activity, lead, pipeline, quote, campaign, ticket, product


app = FastAPI()
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(accounts.router)
app.include_router(contact.router)
app.include_router(lead.router)
app.include_router(activity.router)
app.include_router(opportunity.router)
app.include_router(pipeline.router)
app.include_router(quote.router)
app.include_router(campaign.router)
app.include_router(ticket.router)
app.include_router(product.router)