from fastapi import FastAPI
from app.routes import doctor, patient, staff

app = FastAPI(
    title="Hospital Management System (HMS) Backend",
    description="Clean Architecture Production-Ready HMS REST API using FastAPI and SQLAlchemy",
    version="1.0.0"
)

# Root checks health/status
@app.get("/", tags=["Health Check"])
def health_check():
    return {"status": "healthy", "service": "Hospital Management System Backend"}

# Assembly of the global API routing table
app.include_router(doctor.router)
app.include_router(patient.router)
app.include_router(staff.router)

if __name__ == "__main__":
    import uvicorn
    # Start app via explicit runner (alternative: run 'uvicorn app.main:app --reload' from workspace root)
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)