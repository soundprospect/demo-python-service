# FastAPI webservice

## Local run

docker build -t fastapi-render-app .
docker run -p 10000:10000 -e PORT=10000 fastapi-render-app

Open http://localhost:10000


## Health check

 will check /health.
