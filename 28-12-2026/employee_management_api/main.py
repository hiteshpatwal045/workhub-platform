from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel


class Student(BaseModel):
  name : str
  department : str
  salary : int

class UpdateStudent(BaseModel):
  name : str | None = None
  department : str | None = None
  salary : int | None = None

app = FastAPI()

employees = [
  {
    "id":1,
    "name": "Hitesh",
    "department": "Engineering",
    "salary": 45000
  },
  {
    "id":2,
    "name": "Rahul",
    "department": "HR",
    "salary": 35000
  },
  {
    "id":3,
    "name": "Aman",
    "department": "Finance",
    "salary": 40000
  }
]


@app.get(
  "/employees",
  status_code=status.HTTP_200_OK
)
def fetchall():
  return employees

@app.get("/employees/{id}")
def fetch_by_id(id: int):

  for emp in employees:
    if emp["id"] == id:
      return emp

  raise HTTPException(
    status_code = status.HTTP_404_NOT_FOUND,
    detail = "Employee Not Found"
  )

@app.post(
  "/employees",
  status_code=status.HTTP_201_CREATED
)
def add_emp(emp : Student):

  new_emp = {
    "id":len(employees) + 1,
    "name" : emp.name,
    "department" : emp.department,
    "salary" : emp.salary
  }
  employees.append(new_emp)
  return new_emp

@app.put(
  "/employees/{id}"
)
def put_emp(
  id : int,
  emp : UpdateStudent
):

  for ind, empp in enumerate(employees):

    if empp["id"] == id:
      updated_emp = {
        "id" : id,
        "name" : emp.name,
        "department" : emp.department,
        "salary" : emp.salary,
      }

      employees[ind] = updated_emp

      return updated_emp

  raise HTTPException(
    status_code = status.HTTP_404_NOT_FOUND,
    detail = "Employee not found"
  )

@app.patch("/employees/{id}")
def patch_emp(
  id : int,
  emp : UpdateStudent
):

  for ind, val in enumerate(employees):
    if val["id"] == id:
      update_emp = emp.model_dump(exclude_unset=True)
      employees[ind].update(update_emp)
      return employees[ind]

  raise HTTPException(
    status_code = status.HTTP_404_NOT_FOUND,
    detail = "Employee not found"
  )



@app.delete(
  "/employees/{id}",
  status_code=status.HTTP_200_OK
)
def delete(
  id : int
):
  for ind, emp in enumerate(employees):
    if emp["id"] == id:
      delete_emp = employees.pop(ind)
      return "Employee Deleted"

  raise HTTPException(
    status_code = status.HTTP_404_NOT_FOUND,
    detail = "Employee not found"
  )
