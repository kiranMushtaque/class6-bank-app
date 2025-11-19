# backend/main.py  ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Database connection
engine = create_engine("postgresql://postgres:123@localhost:5432/bank_db")
Session = sessionmaker(bind=engine)
Base = declarative_base()

# Models
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    pin = Column(String)           # ←←← PIN column hai a
    balance = Column(Float, default=0.0)

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    type = Column(String)                    # deposit / transfer
    amount = Column(Float)
    recipient_name = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

# Create tables (agar nahi hain toh)
Base.metadata.create_all(engine)

app = FastAPI()

# Request models
class LoginRequest(BaseModel):
    name: str
    pin: str

class AmountRequest(BaseModel):
    amount: float

class TransferRequest(BaseModel):
    recipient_name: str
    amount: float

# 
# 1. LOGIN
@app.post("/login")
def login(req: LoginRequest):
    s = Session()
    user = s.query(User).filter(User.name == req.name, User.pin == req.pin).first()
    s.close()
    if user:
        return {"id": user.id, "name": user.name, "balance": user.balance}
    return {"error": "invalid"}, 401

# 2. DEPOSIT
@app.post("/deposit/{user_id}")
def deposit(user_id: int, req: AmountRequest):
    s = Session()
    user = s.query(User).filter(User.id == user_id).first()
    user.balance += req.amount
    t = Transaction(user_id=user_id, type="deposit", amount=req.amount)
    s.add(t)
    s.commit()
    s.close()
    return {"id": user.id, "name": user.name, "balance": user.balance}

# 3. TRANSFER
@app.post("/transfer/{user_id}")
def transfer(user_id: int, req: TransferRequest):
    s = Session()
    sender = s.query(User).filter(User.id == user_id).first()
    recipient = s.query(User).filter(User.name == req.recipient_name).first()
    
    if not recipient:
        s.close()
        return {"error": "Recipient not found"}, 404
        
    if sender.balance < req.amount:
        s.close()
        return {"error": "Insufficient balance"}, 400
    
    sender.balance -= req.amount
    recipient.balance += req.amount
    
    # Sender record
    t1 = Transaction(user_id=user_id, type="transfer", amount=req.amount, recipient_name=req.recipient_name)
    # Receiver  record
    t2 = Transaction(user_id=recipient.id, type="deposit", amount=req.amount, recipient_name=sender.name)
    
    s.add(t1)
    s.add(t2)
    s.commit()
    s.close()
    
    return {"id": sender.id, "name": sender.name, "balance": sender.balance}

# 4. HISTORY 
@app.get("/history/{user_id}")
def history(user_id: int):
    s = Session()
    user = s.query(User).filter(User.id == user_id).first()
    
    trans = s.query(Transaction).filter(
        (Transaction.user_id == user_id) |
        (Transaction.recipient_name == user.name)
    ).order_by(Transaction.timestamp.desc()).all()
    
    history_list = []
    for t in trans:
        if t.type == "deposit" and t.user_id == user_id:
            history_list.append(f"Deposit → +PKR {t.amount:,.0f}")
        elif t.type == "transfer" and t.user_id == user_id:
            history_list.append(f"Transfer → {t.recipient_name} → -PKR {t.amount:,.0f}")
        elif t.type == "deposit" and t.recipient_name == user.name:
            sender = s.query(User).filter(User.id == t.user_id).first()
            history_list.append(f"Received → {sender.name} → +PKR {t.amount:,.0f}")
    
    s.close()
    return history_list

# Run server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", port=8000, reload=True)