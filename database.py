

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-28e9976e678147a088ac5f75def3e8d0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE1NzI3NDcsInAiOnsicm9hIjp7Im5zIjpbIjZhMzg5N2Q1LWYxZWEtNGYyZC05ZDg4LTg4ZWJmYTlkYThkMCJdfSwicnciOnsibnMiOlsiNmEzODk3ZDUtZjFlYS00ZjJkLTlkODgtODhlYmZhOWRhOGQwIl19fSwicmlkIjoiODAzMjUzNDEtMmNlNC00NDczLWI3ZWYtNWViMDA3MWRiOGU3In0.efwgYc7eyKkZH3gEOCeGathvjQru6psQaQF8LloWGjEutJhBqvpdN4eZyvDqIDqbLMDgeEBgk0dzrfmfWFFVBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

