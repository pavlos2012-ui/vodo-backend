from fastapi import FastAPI

app = FastAPI()

status = {
    "service_online": True,
    "motd": "Welcome to Vodo."
}

@app.get("/public/status")
def get_status():
    return status

@app.put("/admin/status")
def set_status(data: dict):
    status["service_online"] = data.get("service_online", True)
    status["motd"] = data.get("motd", "Welcome to Vodo.")
    return {"success": True}
