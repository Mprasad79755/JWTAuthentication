from fastapi import FastAPI
from database import Base, engine
from api.auth import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
# app.include_router(products)

from fastapi import Depends
from core.deps import get_current_user

@app.get("/secure")
def secure_route(current_user = Depends(get_current_user)):
    return {
        "status": "JWT Protected API",
        "user": {
            "id": current_user.id,
            "email": current_user.email,
            "is_active": current_user.is_active
        }
    }

