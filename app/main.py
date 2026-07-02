from fastapi import FastAPI

app = FastAPI(
    title="Fitness Booking API"
)


@app.get("/")
def home():
    return {
        "message": "Fitness Booking API"
    }