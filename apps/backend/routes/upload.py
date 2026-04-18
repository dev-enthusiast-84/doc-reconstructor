from fastapi import APIRouter, UploadFile, File
from services.pipeline import run_pipeline

router = APIRouter()

@router.post("/")
async def upload(files: list[UploadFile] = File(...)):
    result = await run_pipeline(files)
    return result

@router.get("/test")
def test():
    return {"message": "upload route working"}