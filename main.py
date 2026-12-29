import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import router

app = FastAPI(title="PostGuard", servers=[{"url": "http://localhost:8000"}])
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # the React app
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
