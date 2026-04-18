# Review routesfrom fastapi import APIRouter

router = APIRouter()

# In-memory (MVP) — replace with DB later
approved_batches = set()

@router.post("/approve")
def approve(batch_id: str):
    approved_batches.add(batch_id)
    return {"status": "approved", "batch_id": batch_id}

@router.post("/reject")
def reject(batch_id: str):
    if batch_id in approved_batches:
        approved_batches.remove(batch_id)
    return {"status": "rejected", "batch_id": batch_id}