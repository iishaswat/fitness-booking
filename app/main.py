from fastapi import FastAPI

from app.database import Base, engine
from app.routers import users, classes, bookings

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fitness Booking API",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(classes.router)
app.include_router(bookings.router)


@app.get("/")
def home():
    return {
        "message": "Fitness Booking API Running"
    }