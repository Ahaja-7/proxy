from fastapi import FastAPI


app = FastAPI(title="Proxy FastAPI", version="1.0.0")


@app.get("/")
def root() -> dict[str, object]:
    return {
        "message": "nginx proxy server",
        "routes": {
            "proxy_health": "/health",
            "was_health": "/was/health",
            "items": "/items",
        },
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "proxy_server"}



