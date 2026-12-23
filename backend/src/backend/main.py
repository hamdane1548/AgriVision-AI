from backend.Settings import Settings
from backend.factory.app_factory import ApiGateway
from backend.repository.s3_bucket import S3_objectStorage
from loguru import logger as log
from backend.repository.Postgres import Postgres
settings = Settings.load_env()

Postgres.initialize()

Postgres.create_table()

test = Postgres.check_table("users")
log.info(f"the table has been create {test}")
app = ApiGateway.create_app(settings=settings)
#log.info(f"{object.check_bucket_exist(settings.S3_BUCKET_NAME)}")
@app.get("/")
def hello():
      return {"message": "Hello AgriVision AI!"}
