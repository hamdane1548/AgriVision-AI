from fastapi import FastAPI
from loguru import logger as log
import datetime as date
import uvicorn
class ApiGateway:
    # custom decorator
    def log_function(func):
        def wrapper(*args,**kwargs):
            log.info(f"Api Gateway has been invoked  at {date}")
            return func(*args , **kwargs)
        return wrapper
    # function to init the api gateway
    @log_function
    def __init__(self):
        try:
            _api_gateway = FastAPI(
                title="Backend Public",
            description= 
             """
              This is for the public agi gateway for the pubic agent 
              to put the document into the bucket  also to validate the iformation of the. files

             """,
             version="1.0.0",
             docs_url="/docs",
             redoc_url="/redoc",
             openapi_url="/openapi.json"
            )
            # include the router
            
        except RuntimeError as error:
            log.error(f"error when try to init the Api Gateway {error}")
            raise
    def run(self):
         uvicorn.run("backend.api.ApiGateway:app",host="0.0.0.0",reload=True, use_colors=False)
if __name__ == "__main__":
    gateway = ApiGateway()
    gateway.run()

