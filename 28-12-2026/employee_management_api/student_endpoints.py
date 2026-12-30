from fastapi import FastAPI, HTTPException, status, Path
from typing import Annotated

from data import (
  students,
  ResponseStudent,
  Category
)


app = FastAPI()


@app.get(
  "/getcategory/{category}",
  summary = "Getting the category",
  status_code = status.HTTP_200_OK
)
def get_category(category: Category):

  return {
    "category" : category
  }



# Endpoints started for fetching the data
@app.get(
  "/students",
  status_code = status.HTTP_200_OK,
  response_model = list[ResponseStudent]
)
def get_all_students():
  return students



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