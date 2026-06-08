from fastapi import FastAPI
from route import transaction
 
app = FastAPI()
app.include_router(transaction.router)