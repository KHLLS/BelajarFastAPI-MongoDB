from bson import ObjectId
from config.config import db
from models.model_helper import fix_obj

class RepositoryTransaction():
    def __init__(self,db=db):
        self.coll = db.get_collection("transaction")
        
    def insert_transaction(self,data:dict):
        result = self.coll.insert_one(data)
        return str(result.inserted_id)

    def get_filtered(self,tipe=None, method=None):
        query = {}
        if tipe:
            query["tipe"] = tipe.value
        if method:
            query["method"] = method.value
        return [fix_obj(t) for t in self.coll.find(query)]
    
    def get_by_id(self,id:str):
        result = self.coll.find_one({
            "_id":ObjectId(id)
        })
        return fix_obj(result) if result else None

    def update_transaction(self,id:str, data:dict):
        self.coll.update_one({
            {"_id":ObjectId(id)},
            {"$set":data}
        })

    def delete_transaction(self,id:str):
        self.coll.delete_one({"_id":ObjectId(id)})
