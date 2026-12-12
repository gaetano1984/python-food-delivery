from schemas import Register, Login
from db import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy import text
import bcrypt
from datetime import datetime, timezone
import hashlib
import secrets
import string
import zlib

router = APIRouter()

@router.post('/user/register')
def register(item: Register, db: Session = Depends(get_db)):
    result = db.execute(text("select id from users where email = :email"), {"email": item.username}).first()
    if result is not None:
        raise HTTPException(status_code=409, detail="Utente già registrato")
    hashed = bcrypt.hashpw(item.password.encode(), bcrypt.gensalt(rounds=12)).decode()
    hashed = hashed.replace("$2b$", "$2y$", 1)   # formato Laravel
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
    hashed = result.password.replace("$2y$", "$2b$", 1)
    if not bcrypt.checkpw(item.password.encode(), hashed.encode()):
        raise HTTPException(status_code=401, detail="Unauthorized")

    # Token come Sanctum: 40 caratteri casuali + CRC32 esadecimale; nel DB solo lo SHA-256
    alphabet = string.ascii_letters + string.digits
    entropy = "".join(secrets.choice(alphabet) for _ in range(40))
    plain = entropy + format(zlib.crc32(entropy.encode()) & 0xFFFFFFFF, "08x")
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    insert = db.execute(
        text(
            "INSERT INTO personal_access_tokens "
            "(tokenable_type, tokenable_id, name, token, abilities, created_at, updated_at) "
            "VALUES (:type, :uid, :name, :token, :abilities, :ts, :ts)"
        ),
        {
            "type": "App\\Models\\User",
            "uid": result.id,
            "name": "auth_token",
            "token": hashlib.sha256(plain.encode()).hexdigest(),
            "abilities": '["*"]',
            "ts": now,
        },
    )
    db.commit()

    return {"token": f"{insert.lastrowid}|{plain}"}