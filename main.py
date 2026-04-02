from fastapi import FastAPI

app = FastAPI()

status = {
    "service_online": True,
    "motd": "Welcome to Vodo."
}

keys = []

@app.get("/public/status")
def get_status():
    return status

@app.put("/admin/status")
def set_status(data: dict):
    status["service_online"] = data.get("service_online", True)
    status["motd"] = data.get("motd", "Welcome to Vodo.")
    return {"success": True}

# 🔑 CREATE KEY
@app.post("/admin/add_key")
def add_key(data: dict):
    key = data.get("key")
    if key and key not in keys:
        keys.append(key)
        return {"success": True}
    return {"success": False}

# 🔍 CHECK KEY
@app.post("/public/check_key")
def check_key(data: dict):
    key = data.get("key")
    return {"valid": key in keys}

# 📋 GET ALL KEYS
@app.get("/admin/keys")
def get_keys():
    return {"keys": keys}
