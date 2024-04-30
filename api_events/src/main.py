from fastapi import FastAPI
from api.v1.endpoints import router as api_router
import uvicorn

app = FastAPI()

app.include_router(api_router, prefix="/api/v1")



if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
