import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker

# 1. Recupera la stringa di connessione dalle variabili d'ambiente (definite nel docker-compose.yml)
# Nota: usa 'db' come host se sei all'interno dei container Docker
DATABASE_URL = os.getenv("DATABASE_URL")

# 2. Configura l'engine e la sessione di SQLAlchemy
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. Dipendenza (Dependency Injection) per aprire e chiudere la sessione del DB per ogni richiesta
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()