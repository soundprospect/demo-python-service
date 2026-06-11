from fastapi import FastAPI, Request

app = FastAPI(title="FastAPI Webservice")

@app.get("/")
def root():
    return {"message": "Hello from FastAPI webservice"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-App"] = "fastapi-ws"
    return response
