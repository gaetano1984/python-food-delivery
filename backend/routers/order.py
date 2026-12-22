import os
from stripe import StripeClient, SignatureVerificationError
from fastapi import APIRouter, Depends, Request, Header, HTTPException
from schemas import PlaceOrder
from sqlalchemy import text
from sqlalchemy.orm import Session
from auth import check_token
from db import get_db
from datetime import datetime, timezone
import json

router = APIRouter(tags=["Ordini"])

async def raw_body(request: Request) -> bytes:
    return await request.body()

@router.post('/stripe/webhook')
def stripe_webhook(payload: bytes = Depends(raw_body), stripe_signature: str | None = Header(default=None), db: Session = Depends(get_db)):
    try:
        if not stripe_signature: 
            raise HTTPException(status_code=400)
        event = StripeClient(os.getenv('STRIPE_SECRET_KEY')).construct_event(payload, stripe_signature, os.getenv('STRIPE_WEBHOOK_SECRET'))
        if event.type == 'checkout.session.completed':
            # cambiare ordine a paid
            db.execute(
                text(
                    "update orders set status = :new_status, updated_at=:ts where stripe_session_id = :stripe_session_id and status = :status"
                ),
                {
                    'stripe_session_id': event.data.object.id,
                    'new_status': 'paid',
                    'status': 'placed',
                    'ts': datetime.now(timezone.utc).replace(tzinfo=None)
                }
            )
            db.commit()
        if event.type == 'checkout.session.expired':
            # cambiare ordine a error
            db.execute(
                text(
                    "update orders set status = :new_status, updated_at=:ts where stripe_session_id = :stripe_session_id and status = :status"
                ),
                {
                    'stripe_session_id': event.data.object.id,
                    'new_status': 'error',
                    'status': 'placed',
                    'ts': datetime.now(timezone.utc).replace(tzinfo=None)
                }
            )
            db.commit()
        return {"received": True}       
        
    except SignatureVerificationError:
        raise HTTPException(status_code=400)
    except ValueError:
        raise HTTPException(status_code=400)
        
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