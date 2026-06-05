

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1b47e9002ddf43cb8d76ebf47398118c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA2NjkwMzYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU5ODI1LTJjMDEtNzFiYy1hNmI1LTcxZjU2NTM4MmRhMiJdfSwicnciOnsibnMiOlsiMDE5ZTk4MjUtMmMwMS03MWJjLWE2YjUtNzFmNTY1MzgyZGEyIl19fSwicmlkIjoiNTVjNmRhOTMtYTUwNC00ZmJkLThiN2QtNDJmMDcyZWFjMmUzIn0.nYpfe82NRIdeMVJ747rlQCrixhZU5Am6MVHV6PArkm4np33CEFJqXpwgrx672ynxDIwuSzwJ4BlXfJ3uCiMAAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

