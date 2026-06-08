from pydantic import BaseModel, Field
from typing import Optional
from enums.enum import Tipe, Method

class InpuTransaction(BaseModel):
    tipe:Tipe
    amount:int = Field(gt=0)
    notes:Optional[str] = None
    method:Method