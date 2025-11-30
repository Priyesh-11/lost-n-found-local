from fastapi import Request, status
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded

async def global_exception_handler(request: Request, exc: Exception):
    import traceback
    error_detail = str(exc)
    traceback_str = traceback.format_exc()
    print(f"ERROR: {error_detail}")
    print(traceback_str)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": f"Internal Server Error: {error_detail}"},
    )

async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        content={"detail": f"Rate limit exceeded: {exc.detail}"},
    )
