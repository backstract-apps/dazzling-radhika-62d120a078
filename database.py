

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d8aad958c86b43049a28fb1421095d29-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3MzMyNDUsInAiOnsicm9hIjp7Im5zIjpbIjVjMjgzZTZkLTY5ZTMtNDZjOS05ZDc0LTc0ODQzNGU5MGM3NyJdfSwicnciOnsibnMiOlsiNWMyODNlNmQtNjllMy00NmM5LTlkNzQtNzQ4NDM0ZTkwYzc3Il19fSwicmlkIjoiNzA3ZjU4ZDEtYmU4YS00OTQxLWEyZDItMTEyMTQwODU4MjViIn0.pTgqvp15r24fSgj5do_i3hu5MBHqpsRl3gPJudjuzjnBNQpoyUi4XeVGTnRGi4fpShSqQ2yMYo9BqQPMi_JXAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

