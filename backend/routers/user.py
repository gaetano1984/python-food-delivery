from schemas import Register, Login
from db import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy import text
from datetime import datetime, timezone
from auth import verify_password, hash_password, issue_token

router = APIRouter(tags=["Utenti"])

@router.post('/user/register')
def register(item: Register, db: Session = Depends(get_db)):
    result = db.execute(text("select id from users where email = :email"), {"email": item.username}).first()
    if result is not None:
        raise HTTPException(status_code=409, detail="Utente già registrato")
    hashed = hash_password(item.password)
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    insert = db.execute(
        text(
            "INSERT INTO users(email, password, name, lastname, created_at, updated_at) values (:email, :password, :name, :lastname, :created_at, :updated_at)"
        ),
        {
            'email': item.username,
            'password': hashed,
            'name': item.name,
            'lastname': item.lastname,
            'created_at': now,
            'updated_at': now
        }
    )
    db.commit()

    return {'ok': 'Utente registrato correttamente'}


@router.post('/user/login')
def login(item: Login, db: Session = Depends(get_db)):
    result = db.execute(text("select id, password from users where email = :email"), {"email": item.username}).first()
    if not result:
        raise HTTPException(status_code=401, detail="Unauthorized")
    if not verify_password(item.password, result.password):
        raise HTTPException(status_code=401, detail="Unauthorized")
    token = issue_token(db, result.id)
    return {"token": token}