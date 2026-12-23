from fastapi import APIRouter
from loguru import logger
from fastapi.exceptions import HTTPException
from backend.schemas.Images import Upload
from fastapi import Form,File,UploadFile
from backend.repository.s3_bucket import S3_objectStorage
from backend.services.validation.image_validator import Image_Validator
from backend.repository.Postgres import Postgres
from backend.exception.ImageExceptions import (
    ImageValidationException,
    ImageStorageException,
    ImageDatabaseException
)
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
        images_filter = Image_Validator.validation_extension(images)
        images_filter = Image_Validator.mme_validation(images_filter)
        images_filter = Image_Validator.size_validation(images_filter)
        images_filter = Image_Validator.integrity_validation(images_filter)
        images_filter = Image_Validator.image_dimensions_validation(images_filter)
        # know after process the image we need to save the images into minio and postgres
        # save the files into the the s3_bucket and return the path where we save the images 
        if not images_filter:
                raise ImageValidationException(
                    "No valid images found after validation"
                )
        # save the user into postgres and declencche the pipeline or traitement of data
    except ImageValidationException as error:
            raise HTTPException(
                   status_code=400,
                   detail=str(error)
            )
    except Exception as error:
        logger.exception(f"Error uploading document: {error}")
        raise HTTPException(
            status_code=500,
            detail="Document upload failed"
        )
    # upload s3 bucket
    try:
     bucekt = S3_objectStorage()
     insert_path = bucekt.upload_content(user_name=first_last_name,files_images=images_filter)
     if not insert_path:
                raise ImageStorageException(
                    "No images were uploaded to s3 bucket"
                )
    except ImageStorageException as error:
            raise HTTPException(
                               status_code=400,
                               detail=str(error)
                        )

    except Exception as e:
            logger.exception("MinIO upload failed")
            raise HTTPException(
                        status_code=500,
                        detail="Document upload failed"
                    )

    # insert into s3 bucket
    try:
            result = Postgres.insert_data(
                user_name=first_last_name,
                email=email,
                phone=phone,
                path=insert_path
            )
            if not result:
                   raise ImageDatabaseException(
                           "Images data base failed to upload "  
                   )
            return {
                "message": "Images uploaded successfully",
                "user": email,
                "images": result
            }
    except ImageDatabaseException as error:
            raise HTTPException(
                                          status_code=400,
                                          detail=str(error)
                                   )
    except Exception as e:
            logger.exception("PostgreSQL persistence failed")
            raise HTTPException(
                        status_code=500,
                        detail="Document upload failed"
                    )
          