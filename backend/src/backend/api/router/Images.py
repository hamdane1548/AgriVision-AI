from fastapi import APIRouter
from loguru import logger
from fastapi.exceptions import HTTPException
from backend.schemas.Images import Upload
router = APIRouter(
    prefix="/document",
    tags=["images"]
)
@router.post("/upload")
async def UploadImages(upload_images: Upload):
    try:
        return {
        "plant":"hello oussama"
        }
        # save the user into postgres and declencche the pipeline or traitement of data
    except HTTPException:
        raise
    except Exception as error:
        logger.exception(f"Error uploading document: {error}")
        raise HTTPException(
            status_code=500,
            detail="Document upload failed"
        )