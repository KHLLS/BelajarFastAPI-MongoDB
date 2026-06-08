from fastapi import APIRouter, HTTPException, status
from schemas.transaction import InpuTransaction, Tipe, Method
from models import transaction as trx
router = APIRouter(prefix="/transaction", tags=["transaction"])

@router.get("/")
def get_all(tipe:Tipe = None,method:Method = None):
    return trx.get_filtered(tipe,method)

@router.get("/{id}")
def get_by_id(id:str):
    result = trx.get_by_id(id)
    if result:
        return result
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Transaction id:{id} Not Found")


@router.put("/{id}")
def update(id:str,input:InpuTransaction):
    trx.update(id,input.model_dump())
    return {"message":"updated"}

@router.post("/")
def create(input:InpuTransaction):
    id = trx.insert(input.model_dump())
    return {"id":id}

@router.delete("/")
def delete(id:str):
    trx.delete(id)
    return {"message":"deleted"}
