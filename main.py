from fastapi import FastAPI
from model import student,courses


from database import Base,engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management")
