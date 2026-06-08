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