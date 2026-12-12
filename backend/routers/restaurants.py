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

from auth import check_token

router = APIRouter()

@router.get('/restaurants/list', dependencies=[Depends(check_token)])
def restaurants_list(db: Session = Depends(get_db)):
    restaurant = db.execute(
        text(
            "select id, type, name, address from restaurants"
        )
    )

    lista = []
    for r in restaurant:
        lista.append({
            'id': r.id
            ,'type': r.type
            ,'name': r.name
            ,'address': r.address
        })

    return {"restaurants": lista}

@router.get('/restaurants/{id}/menu', dependencies=[Depends(check_token)])
def restaurant_menu(id: int, db: Session = Depends(get_db)):
    restaurant = db.execute(
        text(
            "select name, type, address, city, CAP from restaurants where id = :id"
        )
        ,{
            'id': id
        }
    ).mappings().first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    dishes = db.execute(
        text(
            "select dish.category_id, dish.id, dish.name, dish.price, dish.price_id, dish_categories.dish_category " \
            "from dish " \
            "join dish_categories " \
            "   on dish.category_id = dish_categories.id " \
            "join restaurant_dishes " \
            "   on dish.id = restaurant_dishes.dishes_id " \
            "where restaurant_dishes.restaurant_id = :id"
        )
        ,{
            'id': id
        }
    )

    lista = {}
    for d in dishes:
        if d.category_id not in lista:
            lista[d.category_id] = {
                'id': d.category_id
                ,'category': d.dish_category
                ,'dishes': []
            }
        lista[d.category_id]['dishes'].append({
            'id': d.id
            ,'name': d.name
            ,'price': str(d.price)
            ,'price_id': d.price_id
        })

    return {"menu": list(lista.values()), "restaurant": restaurant}