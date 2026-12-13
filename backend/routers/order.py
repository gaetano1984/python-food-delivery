import os
from stripe import StripeClient
from fastapi import APIRouter, Depends
from schemas import PlaceOrder
from sqlalchemy import text
from sqlalchemy.orm import Session
from auth import check_token
from db import get_db
from datetime import datetime, timezone
import json

router = APIRouter(tags=["Ordini"])

@router.post('/order/place')
def place_order(item: PlaceOrder, user_id = Depends(check_token), db: Session = Depends(get_db)):
    line_items = []
    for k in item.cart:
        line_items.append({
            "price": k.price_id
            ,"quantity": k.quantity
        })
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    stripe_key = os.getenv('STRIPE_SECRET_KEY')
    client = StripeClient(stripe_key)    
    session = client.v1.checkout.sessions.create({
        "success_url": os.getenv('STRIPE_SUCCESS_URL'),
        "cancel_url": os.getenv('STRIPE_CANCEL_URL'),
        "line_items": line_items,
        "mode": "payment"
    })

    insert = db.execute(
        text(
            "insert into orders(user_id, restaurant_id, `order`, status, stripe_session_id, created_at, updated_at) values "
            "(:user_id, :restaurant_id, :order, 'placed', :stripe_session_id, :ts, :ts)"
        )
        ,{
            'user_id': user_id
            ,'restaurant_id': item.restaurant_id
            ,'order': json.dumps(line_items)
            ,'stripe_session_id': session.id
            ,'ts': now
        }
    )
    db.commit()

    
    return {"url": session.url}