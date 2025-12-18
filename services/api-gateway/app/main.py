from fastapi import FastAPI
from app.routes.users import router as users_router

app = FastAPI(title="DS3 API Gateway")

app.include_router(users_router)


@app.get("/health")
def health():
    return {"status": "ok"}

