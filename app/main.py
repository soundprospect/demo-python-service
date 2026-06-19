import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.settings import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
    expose_headers=["X-Process-Time", "X-App"],
    max_age=3600,
)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.6f}"
    response.headers["X-App"] = "fastapi-render"
    return response

@app.get("/")
def root():
    return {"message": "Hello from FastAPI on Render"}

@app.get("/health")
def health():
    return {"status": "ok"}