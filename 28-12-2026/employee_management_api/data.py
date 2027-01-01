from pydantic import BaseModel
from enum import Enum

class Category(str , Enum):
  SE = "Software Engineer"
  SA = "System Analyst"
  SD = "Senior Developer"
  TL = "Team Lead"
  AE = "Associate Engineer"


class HeaderName(str, Enum):
  HOST = "host"
  USER_AGENT = "user-agent"
  ACCEPT = "accept"
  AUTHORIZATION = "authorization"
  CONTENT_TYPE = "content-type"


class RequestStudent(BaseModel):
  student_id : int
  name : str
  age : int
  company : str
  designation : str
  salary : float


class ResponseStudent(BaseModel):
  student_id : int | None = None
  name : str | None = None
  age : int | None = None
  designation : str | None = None


students = [
  RequestStudent(student_id=1, name="Aarav Sharma", age=24, company="Infosys", designation="Software Engineer", salary=650000.0),
  RequestStudent(student_id=2, name="Priya Patil", age=26, company="TCS", designation="System Analyst", salary=720000.0),
  RequestStudent(student_id=3, name="Rohan Deshmukh", age=28, company="Wipro", designation="Senior Developer", salary=1150000.0),
  RequestStudent(student_id=4, name="Sneha Kulkarni", age=23, company="Accenture", designation="Associate Engineer", salary=550000.0),
  RequestStudent(student_id=5, name="Vikram Joshi", age=31, company="Tech Mahindra", designation="Team Lead", salary=1600000.0),
  RequestStudent(student_id=6, name="Aarav Sharma", age=27, company="Capgemini", designation="Senior Developer", salary=1050000.0),
  RequestStudent(student_id=7, name="Priya Patil", age=23, company="Cognizant", designation="Associate Engineer", salary=500000.0),
  RequestStudent(student_id=8, name="Rohan Deshmukh", age=33, company="Infosys", designation="Team Lead", salary=1750000.0),
  RequestStudent(student_id=9, name="Neha Gupta", age=25, company="TCS", designation="Software Engineer", salary=680000.0),
  RequestStudent(student_id=10, name="Amit Verma", age=29, company="HCLTech", designation="System Analyst", salary=900000.0),
  RequestStudent(student_id=11, name="Pooja Nair", age=30, company="Wipro", designation="Senior Developer", salary=1250000.0),
  RequestStudent(student_id=12, name="Aarav Sharma", age=22, company="Accenture", designation="Associate Engineer", salary=480000.0),
  RequestStudent(student_id=13, name="Karan Mehta", age=34, company="Capgemini", designation="Team Lead", salary=1850000.0),
  RequestStudent(student_id=14, name="Sneha Kulkarni", age=27, company="Tech Mahindra", designation="Software Engineer", salary=780000.0),
  RequestStudent(student_id=15, name="Neha Gupta", age=28, company="Cognizant", designation="System Analyst", salary=860000.0),
]
