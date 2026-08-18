from fastapi import FastAPI
from database import Base, engine
from models.user_model import UserModel
from routers import auth_router, prescription_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MedCare E-Prescription API")

app.include_router(auth_router.router)
app.include_router(prescription_router.router)
