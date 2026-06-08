from fastapi import APIRouter, HTTPException, status
from models.model_transaction import InpuTransaction
from enums.enum import Tipe, Method 
from repository.repository_transaction import RepositoryTransaction
repo = RepositoryTransaction()

router = APIRouter(prefix="/api/v1/transaction")

@router.get("/")
def get_all(tipe:Tipe = None,method:Method = None):
    return repo.get_filtered(tipe,method)

@router.get("/{id}")
def get_by_id(id:str):
    result = repo.get_by_id(id)
    if result:
        return result
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Transaction id:{id} Not Found")

@router.put("/{id}")
def update(id:str,input:InpuTransaction):
    repo.update_transaction(id,input.model_dump())
    return {"message":"updated"}

@router.post("/")
def create(input:InpuTransaction):
    id = repo.insert_transaction(input.model_dump())
    return {"id":id}

@router.delete("/")
def delete(id:str):
    repo.delete_transaction(id)
    return {"message":"deleted"}
