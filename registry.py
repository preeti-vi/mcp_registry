from fastapi import FastAPI
import json
import uvicorn

app = FastAPI()

# Load your registry data
with open("new_registry.json") as f:
    registry_data = json.load(f)

@app.get("/v0.1/servers")
@app.get("/v0/servers")
def get_all_servers():
    return registry_data

@app.get("/v0.1/servers/{server_name}/versions/latest")
@app.get("/v0/servers/{server_name}/versions/latest")
def get_latest_version(server_name: str):
    # Find and return specific server
    for server in registry_data["servers"]:
        if server["server"]["name"] == server_name:
            return server
    return {"error": "Server not found"}

@app.get("/v0.1/servers/{server_name}/versions/{version}")
@app.get("/v0/servers/{server_name}/versions/{version}")
def get_specific_version(server_name: str, version: str):
    # Same logic as latest for your single server
    return get_latest_version(server_name)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
