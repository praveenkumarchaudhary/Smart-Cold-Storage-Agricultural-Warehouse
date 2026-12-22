from fastapi import FastAPI,Path,HTTPException
from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Optional
import json

class student(BaseModel):
    name:str=Field(max_length=10)
    email:EmailStr
    GitHub_Link:AnyUrl
    age:int=Field(gt=0,lt=18)
    marks:float=Field(gt=0)
    skill:Optional[List[str]]=None

app = FastAPI()


# Load student data from JSON file
def Load_Data():
    with open("student.json", "r") as file:
        data = json.load(file)
        return data


# Get all students
@app.get("/student")
def student():
    data = Load_Data()
    return data


# Get a specific student
@app.get("/student/{student_id}")
def view_student(student_id: str=Path(...,description='id of the patient',example='101')):
    data = Load_Data()

    if student_id in data:
        return data[student_id]

    raise HTTPException(status_code=404 ,detail="studen not found")