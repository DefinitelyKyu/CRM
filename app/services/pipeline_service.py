from app.core.supabase import supabase

def get_pipeline():
    res = supabase.table("deals").select("*").execute()
    deals = res.data

    pipeline = {}

    for deal in deals:
        stage = deal.get("status", "unknown")
        if stage not in pipeline:
            pipeline[stage] = []
        pipeline[stage].append(deal)

    return pipeline


def get_stages():
    return [
        "lead",
        "qualified",
        "proposal",
        "closed"
    ]