from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
import os

from database import engine, Base, get_db
import models
import schemas
from security import hash_password, verify_password, create_access_token
from auth import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
frontend_url = os.getenv("FRONTEND_URL")
if frontend_url:
    origins.append(frontend_url.rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Hello, SkillSwap!"}


@app.post("/signup", response_model=schemas.UserOut)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = models.User(
        name=user.name,
        email=user.email,
        password_hash=hash_password(user.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/login", response_model=schemas.Token)
def login(credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == credentials.email).first()
    if not user or not verify_password(credentials.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Wrong email or password")

    token = create_access_token(user.id)
    return {"access_token": token, "token_type": "bearer"}


@app.get("/me", response_model=schemas.UserOut)
def me(current_user: models.User = Depends(get_current_user)):
    return current_user

@app.get("/skills", response_model=list[schemas.SkillOut])
def list_skills(db: Session = Depends(get_db)):
    return db.query(models.Skill).order_by(models.Skill.name).all()


@app.post("/my-skills", response_model=schemas.UserSkillOut)
def add_my_skill(
    data: schemas.UserSkillCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    name = data.skill_name.strip().title()

    skill = db.query(models.Skill).filter(models.Skill.name == name).first()
    if not skill:
        skill = models.Skill(name=name)
        db.add(skill)
        db.commit()
        db.refresh(skill)

    existing = (
        db.query(models.UserSkill)
        .filter(
            models.UserSkill.user_id == current_user.id,
            models.UserSkill.skill_id == skill.id,
            models.UserSkill.type == data.type,
        )
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="You already added this skill")

    user_skill = models.UserSkill(
        user_id=current_user.id, skill_id=skill.id, type=data.type
    )
    db.add(user_skill)
    db.commit()
    db.refresh(user_skill)
    return user_skill


@app.get("/my-skills", response_model=list[schemas.UserSkillOut])
def my_skills(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return (
        db.query(models.UserSkill)
        .filter(models.UserSkill.user_id == current_user.id)
        .all()
    )


@app.delete("/my-skills/{user_skill_id}")
def delete_my_skill(
    user_skill_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    user_skill = (
        db.query(models.UserSkill)
        .filter(
            models.UserSkill.id == user_skill_id,
            models.UserSkill.user_id == current_user.id,
        )
        .first()
    )
    if not user_skill:
        raise HTTPException(status_code=404, detail="Skill not found")

    db.delete(user_skill)
    db.commit()
    return {"message": "Skill removed"}


@app.get("/matches", response_model=list[schemas.MatchOut])
def get_matches(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    my_rows = (
        db.query(models.UserSkill)
        .filter(models.UserSkill.user_id == current_user.id)
        .all()
    )
    i_teach = {r.skill.name for r in my_rows if r.type == "teach"}
    i_learn = {r.skill.name for r in my_rows if r.type == "learn"}

    others = db.query(models.User).filter(models.User.id != current_user.id).all()

    matches = []
    for other in others:
        rows = (
            db.query(models.UserSkill)
            .filter(models.UserSkill.user_id == other.id)
            .all()
        )
        they_teach = {r.skill.name for r in rows if r.type == "teach"}
        they_learn = {r.skill.name for r in rows if r.type == "learn"}

        can_teach_me = sorted(they_teach & i_learn)
        i_can_teach = sorted(they_learn & i_teach)

        if can_teach_me or i_can_teach:
            matches.append(
                {
                    "user": schemas.UserOut.model_validate(other),
                    "they_can_teach_you": can_teach_me,
                    "you_can_teach_them": i_can_teach,
                    "perfect_match": bool(can_teach_me and i_can_teach),
                }
            )

    matches.sort(key=lambda m: m["perfect_match"], reverse=True)
    return matches

from sqlalchemy import or_


@app.post("/bookings", response_model=schemas.BookingOut)
def create_booking(
    data: schemas.BookingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    if data.receiver_id == current_user.id:
        raise HTTPException(status_code=400, detail="You cannot book yourself")

    receiver = db.query(models.User).filter(models.User.id == data.receiver_id).first()
    if not receiver:
        raise HTTPException(status_code=404, detail="User not found")

    booking = models.Booking(
        requester_id=current_user.id,
        receiver_id=receiver.id,
        skill_name=data.skill_name.strip().title(),
        scheduled_at=data.scheduled_at,
        status="pending",
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@app.get("/bookings", response_model=list[schemas.BookingOut])
def my_bookings(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return (
        db.query(models.Booking)
        .filter(
            or_(
                models.Booking.requester_id == current_user.id,
                models.Booking.receiver_id == current_user.id,
            )
        )
        .order_by(models.Booking.scheduled_at)
        .all()
    )


@app.patch("/bookings/{booking_id}", response_model=schemas.BookingOut)
def respond_to_booking(
    booking_id: int,
    data: schemas.BookingStatusUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.receiver_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="Only the person who got the request can answer it"
        )

    if booking.status != "pending":
        raise HTTPException(status_code=400, detail="Already answered")

    booking.status = data.status
    db.commit()
    db.refresh(booking)
    return booking

@app.get("/health")
def health():
    return {"status": "ok"}

@app.patch("/bookings/{booking_id}/cancel", response_model=schemas.BookingOut)
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.requester_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Only the person who requested the session can cancel it",
        )

    if booking.status not in ("pending", "accepted"):
        raise HTTPException(
            status_code=400, detail="This session can no longer be cancelled"
        )

    booking.status = "cancelled"
    db.commit()
    db.refresh(booking)
    return booking