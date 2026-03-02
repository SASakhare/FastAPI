from fastapi import FastAPI
from dotenv import load_dotenv
from . import models
from .database import engine
from .schemas import *
from .routers import post, user, auth,vote
from .config import settings
from fastapi.middleware.cors import CORSMiddleware


load_dotenv()

app = FastAPI()

origins=['*']


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


models.Base.metadata.create_all(bind=engine)


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/")
async def root():
    return {"message": "Welcome to my API"}
