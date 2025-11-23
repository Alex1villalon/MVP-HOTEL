from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.api import availability, reservations, pricing

app = FastAPI(title="Hotel SaaS API", version="1.0.0")

# CORS Configuration
origins = [
    "http://localhost:3000",  # Admin Portal
    "http://localhost:8080",  # Widget dev
    "*",                      # Allow all for MVP
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(availability.router, prefix="/api/v1/availability", tags=["Availability"])
app.include_router(reservations.router, prefix="/api/v1/reservations", tags=["Reservations"])
app.include_router(pricing.router, prefix="/api/v1/pricing", tags=["Pricing"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
