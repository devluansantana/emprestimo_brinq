from fastapi import APIRouter, HTTPException
from schemas.Brinquedo import Brinquedo, BrinquedoCreate
from services import service
from services.Brinquedo as service

router = APIRouter(prefix="/brinquedos", tags=["brinquedos"])

@router.post("/", response_model=Brinquedo)

def criar_payload(brinquedo: BrinquedoCreate):
    return service.criar_brinquedo(brinquedo)