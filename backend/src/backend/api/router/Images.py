from fastapi import APIRouter
from loguru import logger
from fastapi.exceptions import HTTPException
router = APIRouter(
    prefix="/document",
    tags=["images"]
)
@router.get("/upload")
async def UploadImages():
    try:
        return "hello"
        # save the user into postgres and declencche the pipeline or traitement of data
    except HTTPException:
        raise
    except Exception as error:
        logger.exception(f"Error uploading document: {error}")
        raise HTTPException(
            status_code=500,
            detail="Document upload failed"
        )