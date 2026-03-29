from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import train_model
from database import init_db, save_prediction

# ✅ THIS IS IMPORTANT
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB
init_db()

@app.get("/")
def home():
    return {"message": "Stock Prediction API Running"}

@app.get("/predict")
def predict(stock: str):
    result = train_model(stock)

    if result is None:
        return {"error": "Invalid stock symbol or data fetch failed"}

    return result