from fastapi import FastAPI

app = FastAPI(title="Healthcare Agentic AI")

@app.get("/")
def read_root():
    return {"message": "Healthcare Agentic AI API is running!"}
