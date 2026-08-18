from fastapi import Request
from fastapi.responses import JSONResponse

from app.redis_client import redis_client

RATE_LIMIT = 10
WINDOW_SECONDS = 60

async def rate_limit_middleware(request: Request, call_next):
	client_ip = request.client.host
	key = f"rate_limit:{client_ip}"
	request_count = await redis_client.incr(key) 

	if request_count == 1:
		await redis_client.expire(
			key,
			WINDOW_SECONDS
		)

	if request_count > RATE_LIMIT:
		return JSONResponse(
			status_code=429,
			content={
				"detail":"Too many requests"
			}
		)

	response = await call_next(request)

	return response