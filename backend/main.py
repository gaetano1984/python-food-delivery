from fastapi import FastAPI
from routers.user import router as router_user
from routers.restaurants import router as router_restaurant
from routers.order import router as router_orders

app = FastAPI()
app.include_router(router_user)
app.include_router(router_restaurant)
app.include_router(router_orders)