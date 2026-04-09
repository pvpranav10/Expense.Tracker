from fastapi import FastAPI
from .database import engine, Base
from .routers import auth, categories, expenses

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(expenses.router)

@app.get("/")
def read_root():
    return {"message": "Expense Tracker API"}