
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import Base, User, engine  

print("Dropping old tables...")
Base.metadata.drop_all(engine)   
print("Creating new tables with PIN column...")
Base.metadata.create_all(engine)  

Session = sessionmaker(bind=engine)
s = Session()

# Users 
users = [
    {"name": "Alice", "pin": "1234", "balance": 100000},
    {"name": "Bob",   "pin": "5678", "balance": 50000},
    {"name": "Ahmed", "pin": "0000", "balance": 250000},
    {"name": "Sara",  "pin": "9999", "balance": 75000},
]

for u in users:
    if not s.query(User).filter(User.name == u["name"]).first():
        s.add(User(name=u["name"], pin=u["pin"], balance=u["balance"]))

s.commit()
s.close()
print("Seed data added! All 4 users ready with PIN!")