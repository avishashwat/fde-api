from fastapi import APIRouter
from ..models import PredictRequest
from ..logger import get_logger

logger = get_logger("fde-api")

router = APIRouter(prefix="/v1")

@router.get("/health")
async def health():
    logger.info("Health check called")
    return {"status": "ok"}

@router.post("/predict")
async def predict(req: PredictRequest):
    logger.info(f"Predict called with text: {req.text}")
    return {"input": req.text, "message": "This is your first FDE endpoint!"}
