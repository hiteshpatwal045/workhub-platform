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
@app.get(
  "/",
  description="This is the Health CheckUp",
  tags=["HealthCheck"],
  status_code=200,
  response_model=dict
)
def home():
  return {
    "message": "Hello World",
    "status": "Success"
  }

#Second API endpoint
@app.get(
  "/about",
  tags=["HealthCheck"]
)
def about():
  return {
    "application": "FastAPI",
    "purpose": "Learning API development"
  }

#Crud Operations

#Create a student
@app.post(
  "/students",
  tags=["Creating"]
)
def create_student():
  return {
    "msg" : "Student Created Successfully"
  }

#get all students
@app.get(
  "/students",
  tags=["Fetching"]
)
def get_students():
  return {
    "msg" : "All Students Retrieved",
    "students" : ["Hitesh1","Hitesh2","Hitesh3"]
  }

#get a particular id
@app.get(
  "/students/1",
  tags=["Fetching"]
)
def get_student():
  return {
    "id" : 1,
    "name" : "Hitesh Patwal",
    "course" : "Computer Science"
  }

#Update a Student
@app.put(
  "/students/1",
  tags=["Updating"]
)
def update_student():
  return {
    "msg" : "Student updated Successfully"
  }

#Partially update a student
@app.patch(
  "/students/1",
  tags=["Updating"]
)
def partial_update_student():
  return {
    "msg" : "Student partially Updated"
  }

#Deleted a Student
@app.delete(
  "/students/1",
  tags=["Deleting"]
)
def delete_student():
  return {
    "msg" : "Student Deleted Successfully"
  }
