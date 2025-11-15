from dotenv import load_dotenv
from fastapi import FastAPI
from app.routes.pieces import router as pieces_router

load_dotenv()

app = FastAPI()

app.include_router(pieces_router)

@app.get("/")
def read_root():
    return {"message": "There is no missing pieces!"}