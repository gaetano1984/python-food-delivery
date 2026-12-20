from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import text
from sqlalchemy.orm import Session
import hashlib
import hmac
from db import get_db
import bcrypt
import string
import secrets
import zlib
from datetime import datetime, timezone

bearer = HTTPBearer(auto_error=False)

def _verify_token(cred, db):
    # Restituisce la riga del token (id, tokenable_id) o solleva 401
    if cred is None:
        raise HTTPException(status_code=401, detail="Unauthenticated.")
    token_id, sep, plain = cred.credentials.partition("|")         # già senza "Bearer "

    check = db.execute(
        text(
            "select id, tokenable_id, token from personal_access_tokens where id = :id"
        ),
        {
            'id': token_id
        }
    ).first()
    if check is None or not hmac.compare_digest(check.token, hashlib.sha256(plain.encode()).hexdigest()):
        raise HTTPException(status_code=401, detail="Unauthenticated.")
    user = db.execute(
        text(
            "select role from users where id = :id"
        ),
        {
            'id': check.tokenable_id
        }
    ).first()
    if user is None or user.role != 'customer':
        raise HTTPException(status_code=401, detail="Unauthenticated.")
    return check

def check_token(cred: HTTPAuthorizationCredentials | None = Depends(bearer), db: Session = Depends(get_db)):
    # Dipendenza delle rotte protette: restituisce l'id dell'utente
    return _verify_token(cred, db).tokenable_id

def current_token(cred: HTTPAuthorizationCredentials | None = Depends(bearer), db: Session = Depends(get_db)):
    # Come check_token, ma restituisce l'id del token usato nella richiesta (serve al logout)
    return _verify_token(cred, db).id

def revoke_token(db, token_id):
    # Cancella un solo token, come currentAccessToken()->delete() di Sanctum
    db.execute(text("DELETE FROM personal_access_tokens WHERE id = :id"), {"id": token_id})
    db.commit()

def hash_password(password):
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=12)).decode()
    hashed = hashed.replace("$2b$", "$2y$", 1)   # formato Laravel
    return hashed        

def verify_password(password, hashed):
    hashed = hashed.replace("$2y$", "$2b$", 1)
    if not bcrypt.checkpw(password.encode(), hashed.encode()):
        return False
    return True

def issue_token(db, user_id):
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
            "uid": user_id,
            "name": "auth_token",
            "token": hashlib.sha256(plain.encode()).hexdigest(),
            "abilities": '["*"]',
            "ts": now,
        },
    )
    db.commit()
    token = f"{insert.lastrowid}|{plain}"
    return token