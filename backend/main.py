import os
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.database import engine
from app import models
from app.routers import auth, mocs, rebrickable

# 建立所有資料表（User、MOC、Order）
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="LEGO MOC Marketplace API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 掛載所有 Router
app.include_router(auth.router)
app.include_router(mocs.router)
app.include_router(rebrickable.router)


@app.get("/")
def read_root():
    return {"message": "LEGO MOC Marketplace API is running!"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
