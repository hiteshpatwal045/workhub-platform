from fastapi import FastAPI

app = FastAPI(
  title="My First FastAPI Application",
  description="Learning FastAPI from basics",
  version="1.0.0",
  docs_url="/docs",
  redoc_url="/redoc",
  openapi_url="/openapi.json"
)

#First API endpoint
@app.get("/")
def home():
  return {
    "message": "Hello World",
    "status": "Success"
  }

#Second API endpoint
@app.get("/about")
def about():
  return {
    "application": "FastAPI",
    "purpose": "Learning API development"
  }