from fastapi import FastAPI
from app.routes import health

app = FastAPI(title="Healthcare Agentic AI")

# include router
app.include_router(health.router, prefix="/api", tags=["Healthcare"])

@app.get("/")
def read_root():
    return {"message": "Healthcare Agentic AI API is running!"}
