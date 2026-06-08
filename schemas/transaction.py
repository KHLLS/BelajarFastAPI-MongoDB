from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

class Tipe(str,Enum):
    def __str__ (self):
        return str(self.value)
    INCOME = "INCOME"
    OUTCOME = "OUTCOME"
    INVEST = "INVEST"

class Method(str,Enum):
    def __str__ (self):
        return str(self.value)
    CASH = "CASH"
    EWALLET = "EWALLET"

class InpuTransaction(BaseModel):
    tipe:Tipe
    amount:int = Field(gt=0)
    notes:Optional[str] = None
    method:Method