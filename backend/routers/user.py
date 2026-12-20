from schemas import Register, Login
from db import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter, Header
from sqlalchemy import text
from datetime import datetime, timezone
from auth import verify_password, hash_password, issue_token, check_token, current_token, revoke_token
import json
from decimal import Decimal

router = APIRouter(tags=["Utenti"])

@router.get('/user/getorder', dependencies=[Depends(check_token)])
def get_order(user_id = Depends(check_token), db: Session = Depends(get_db)):
    dish_detail = {};
    order = [];
    result = db.execute(
        text(
            "SELECT restaurants.name as ragione_sociale, orders.id, orders.order, orders.created_at, orders.status " \
            "FROM orders " \
            "JOIN restaurants"
            "   ON orders.restaurant_id = restaurants.id" \
            " WHERE user_id = :user_id"
            " ORDER BY orders.created_at desc"
        ),
        {
            'user_id': user_id
        }
    ).all()

    for o in result:
        order_detail = json.loads(o.order)
        dish_detail = {};
        for od in order_detail:
            if od['price'] not in dish_detail.keys():
                result_b = db.execute(
                    text(
                        "SELECT * from dish where price_id = :price_id"
                    ),
                    {
                        'price_id': od['price']
                    }
                ).first()
                if result_b:
                    dish_detail[od['price']] = {
                        'id_dish': result_b.id
                        ,'name': result_b.name
                        ,'price': str(result_b.price)
                        ,'quantity': od['quantity']
                    }
            else:
                dish_detail[od['price']]['quantity'] += od['quantity']

        total = Decimal('0.00')
        for dd in dish_detail.values():
            total += Decimal(dd['price'])*Decimal(dd['quantity'])
        order.append(
            {
                'id': o.id,
                'dishes': list(dish_detail.values()),
                'restaurant': o.ragione_sociale,
                'order_date': o.created_at,
                'status': o.status,
                'total': str(total)
            }
        )

    return {"orders": order}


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
    result = db.execute(text("select id, password, role from users where email = :email"), {"email": item.username}).first()
    if not result:
        raise HTTPException(status_code=401, detail="Unauthorized")
    if not verify_password(item.password, result.password):
        raise HTTPException(status_code=401, detail="Unauthorized")
    if result.role != 'customer':
        raise HTTPException(status_code=401, detail="Unauthorized")
    token = issue_token(db, result.id)
    return {"token": token}

@router.get('/user/me', dependencies=[Depends(check_token)])
def user_me(user_id = Depends(check_token), db: Session = Depends(get_db)):
    result = db.execute(
        text(
            "select name, lastname, email from users where id = :id"
        )
        ,{
            'id': user_id
        }
    ).first()
    if not result: 
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"user": {"name": result.name, "lastname": result.lastname, "email": result.email}}


@router.post('/user/logout')
def logout(token_id: int = Depends(current_token), db: Session = Depends(get_db)):
    # Cancella solo il token di questa richiesta: le altre sessioni dell'utente restano valide
    revoke_token(db, token_id)
    return {"ok": "Logout effettuato"}
    