from fastapi import APIRouter
from database import db

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
async def get_users():

    users = await db.users.find().to_list(None)

    return users


@router.post("/")
async def create_user():

    await db.users.insert_one({"name":"John"})

    return {"message":"Created"}