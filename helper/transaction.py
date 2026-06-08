def fix_obj(doc:str):
    doc["_id"] = str(doc["_id"])
    return doc 