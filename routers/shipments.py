from fastapi import APIRouter

router = APIRouter()

@router.get("/test")
def test_shipments():
    return {"message": "Shipments router is working"}