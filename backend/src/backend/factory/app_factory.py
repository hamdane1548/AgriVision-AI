from fastapi import FastAPI
from loguru import logger as log
from backend.api.router.Images import router as upload_router
from datetime import datetime
from backend.api.router.Images import router
from backend.Settings import Settings
class ApiGateway:
    def log_function(func):
       def wrapper(*args,**kwargs):
          log.info(f"the api gateway has been invokend")
          return func(*args,**kwargs)
       return wrapper
    @log_function
    @staticmethod
    def create_app(settings: Settings)->FastAPI:
        try:
         app = FastAPI(
            title=settings.APP_NAME,
            version=settings.APP_VERSION,
            debug=settings.DEBUG
         )
         app.include_router(router)
         return app
        except RuntimeError as error:
            log.error(f"error when create the application ")