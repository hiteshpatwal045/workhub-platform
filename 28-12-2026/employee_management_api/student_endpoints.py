from fastapi import FastAPI, HTTPException, status, Path, Query, Header
from typing import Annotated

from data import (
  students,
  ResponseStudent,
  Category
)


app = FastAPI()




@app.get(
  "/students/get-headers",
  status_code= status.HTTP_200_OK,
)
def get_headers(
  user_agent : str | None = Header(default= None)
):
  return {
    "headers_info" : user_agent
  }



# Endpoints started for fetching the data
@app.get(
  "/students",
  status_code = status.HTTP_200_OK,
  response_model = list[ResponseStudent]
)
def get_all_students():
  return students


# Pagination
@app.get(
  "/student/departments",
  status_code= status.HTTP_200_OK,
  response_model= list[ResponseStudent]
)
def get_department_wise_student(
  department : Category | None = None,
  skip : Annotated[int,Query(ge=0)] = 0,
  limit : Annotated[int,Query(ge=1,le=50)] = 5,
  age : Annotated[int,Query(ge=18)] = 18
):
  match = []

  for stud in students:
    if department is not None and stud.designation != department:
      continue
    if stud.age < age:
      continue
    match.append(stud)

  if not match:
    raise HTTPException(
      status_code= status.HTTP_404_NOT_FOUND,
      detail= "No student Found"
    )
  return match[skip:skip + limit]



#Fetching the Headers
@app.get(
  "/getcategory/{category}",
  summary = "Getting the category",
  status_code = status.HTTP_200_OK
)
def get_category(category: Category):

  return {
    "category" : category
  }



@app.get(
  "/students/{student_id}",
  status_code = status.HTTP_200_OK,
  response_model = ResponseStudent
)
def get_student_by_id(
  student_id: Annotated[int, Path(gt=0,le=100)]
):
  for emp in students:
    if emp.student_id == student_id:
      return emp

  raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Employee with id : {student_id} not found"
  )




@app.get(
  "/students/names/{name}",
  status_code = status.HTTP_200_OK,
  response_model = list[ResponseStudent]
)
def get_student_by_name(
  name: Annotated[str, Path(min_length=3,max_length=14)]
):
  match = []

  for student in students:
    if student.name.lower() == name.lower():
      match.append(student)

  if not match:
    raise HTTPException(
      status_code = status.HTTP_404_NOT_FOUND,
      detail = f"No student found with name: {name}"
    )

  return match





