def success(message: str, data=None):
    return {"status": True, "message": message, "data": data}

def error(message: str):
    return {"status": False, "message": message}
