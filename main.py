from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth, providers, bookings, admin
import uvicorn
import os

app = FastAPI(
    title="Servio API",
    description="Backend for Servio App",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(providers.router)
app.include_router(bookings.router)
app.include_router(admin.router)

@app.get("/")
async def root():
    return {"app": "Servio API", "status": "running", "docs": "/docs"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)