from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import text
from sqlalchemy.orm import Session
import hashlib
import hmac
from db import get_db

bearer = HTTPBearer(auto_error=False)

def check_token(cred: HTTPAuthorizationCredentials | None = Depends(bearer), db: Session = Depends(get_db)):
    if cred is None:
        raise HTTPException(status_code=401, detail="Unauthenticated.")
    token_id, sep, plain = cred.credentials.partition("|")         # già senza "Bearer "
    
    check = db.execute(
        text(
            "select tokenable_id, token from personal_access_tokens where id = :id"
        ),
        {
            'id': token_id
        }
    ).first()
    if check is None or not hmac.compare_digest(check.token, hashlib.sha256(plain.encode()).hexdigest()):
        raise HTTPException(status_code=401, detail="Unauthenticated.")
    return check.tokenable_id