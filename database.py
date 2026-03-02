

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ddbce24f33b04301bef8186e91521e54-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI0NDE4ODEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNhZGM0LWFkMDEtNzIxMy04YmI1LTg1MWRmZTI3MWFlMiJdfSwicnciOnsibnMiOlsiMDE5Y2FkYzQtYWQwMS03MjEzLThiYjUtODUxZGZlMjcxYWUyIl19fSwicmlkIjoiNjg0OGZkMmEtM2EyYS00YmYwLWJlNzEtNmViMDcyMjJhNGZjIn0.s2SltRpe1L4Zp2Mk0AqQxmci-MG0MR3Zq0T2qzoMq3dHgz6xunjEXqvA713WN-t91dRAtq4uY0vtKE3xwARVBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

