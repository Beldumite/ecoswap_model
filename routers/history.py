from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def history_placeholders():
    return {"message":"History Coming soon"}