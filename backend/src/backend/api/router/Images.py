from fastapi import APIRouter
from loguru import logger
from fastapi.exceptions import HTTPException
from backend.schemas.Images import Upload
from fastapi import Form,File,UploadFile
from backend.repository.s3_bucket import S3_objectStorage
from backend.services.validation.image_validator import Image_Validator
router = APIRouter(
    prefix="/document",
    tags=["images"]
)
@router.post("/upload")
async def UploadImages(
    first_last_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    images: list[UploadFile] = File(...)
):
    try:
        # process_images 
        #images_filter = Image_Validator.validation_extension(upload_images.images)
        #images_filter = Image_Validator.mme_validation(images_filter)
        #images_filter = Image_Validator.size_validation(images_filter)
        #images_filter = Image_Validator.integrity_validation(images_filter)
        #images_filter = Image_Validator.image_dimensions_validation(images_filter)
        # know after process the image we need to save the images into minio and postgres
        # save the files into the the s3_bucket and return the path where we save the images 
        bucekt = S3_objectStorage()
        insert = bucekt.upload_content(user_name=first_last_name,files_images=images)
        return {
        "upload":insert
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