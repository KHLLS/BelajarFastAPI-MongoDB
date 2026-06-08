from bson import ObjectId
from database import transaction_collection as t_coll
from helper.transaction import fix_obj

def get_by_id(id:str):
    result = t_coll.find_one({
        "_id":ObjectId(id)
    })
    return fix_obj(result) if result else None

def get_filtered(tipe=None, method=None):
    query = {}
    if tipe:
        query["tipe"] = tipe.value
    if method:
        query["method"] = method.value
    return [fix_obj(t) for t in t_coll.find(query)]

def insert(data:dict):
    result = t_coll.insert_one(data)
    return str(result.inserted_id)

def update(id:str, data:dict):
    t_coll.update_one({
        {"_id":ObjectId(id)},
        {"$set":data}
    })

def delete(id:str):
    t_coll.delete_one({"_id":ObjectId(id)})
