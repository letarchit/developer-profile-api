from http.client import HTTPException
from sqlalchemy import select
from database import SessionLocal
from db_models import Developer
from models import Profile


def create_profile(profile: Profile):
    db = SessionLocal()

    try:
        developer = Developer(
            name=profile.name, age=profile.age, experience=profile.experience
        )

        db.add(developer)
        db.commit()
        db.refresh(developer)

        return developer

    finally:
        db.close()


def get_profiles():
    db = SessionLocal()

    try:
        statement = select(Developer)
        developers = db.scalars(statement).all()
        return developers
    finally:
        db.close()


def get_profile(profile_id: int):
    db = SessionLocal()

    try:
        statement = select(Developer).where(Developer.id == profile_id)

        developer = db.scalars(statement).first()

        if developer is None:
            raise HTTPException(status_code=404, details="Profile not found")

        return developer

    finally:
        db.close()


def update_profile(profile_id: int, profile: Profile):
    db = SessionLocal()

    try:
        developer = db.get(Developer, profile_id)

        if developer is None:
            raise HTTPException(status_code=404, details="Profile doesn't exist")
        developer.name = profile.name
        developer.age = profile.age
        developer.experience = profile.experience

        db.commit()
        db.refresh(developer)

        return developer

    finally:
        db.close()


def delete_profile(profile_id: int):
    db = SessionLocal()

    try:
        developer = db.get(Developer, profile_id)

        if developer is None:
            raise HTTPException(status_code=404, details="Profile doesn't exist")

        db.delete(developer)
        db.commit()
        return {"message": "Profile deleted successfully"}
    finally:
        db.close()
