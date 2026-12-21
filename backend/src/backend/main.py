from backend.Settings import Settings
from backend.factory.app_factory import ApiGateway


settings = Settings.load_env()

app = ApiGateway.create_app(settings=settings)
@app.get("/")
def hello():
      return {"message": "Hello AgriVision AI!"}
