from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def auth_placeholders():
    return {"message":"Auth Coming soon"}