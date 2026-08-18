from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.middleware.rate_limit import rate_limit_middleware

import os
import socket 

from app.redis_client import redis_client


app = FastAPI(
	title="FastAPI Load Balancer Lab",
	version="1.0.0"
)

app.middleware("http")(rate_limit_middleware)

@app.get("/")
async def root():
	return {
		"message": "FastAPI Load Balancer Lab",
		"hostname": socket.gethostname(),
		"process_id": os.getpid() 
	}