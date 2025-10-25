from fastapi import FastAPI 
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

app = FastAPI()
employee_id = 1

class CreateEmployee(BaseModel):
    name : str
    email: str
    department: str

class Employee(CreateEmployee):
    id :int
    hire_at :datetime

class EmployeeUpdate(BaseModel):
    name : Optional[str] =None
    email: Optional[str] =None
    department: Optional[str] =None

class DataBase:
    def __init__(self):
        self.employ: List[Employee]=[]
    
    def add_employee(self, employ:Employee):
        self.employ.append(employ)

    def get_all_employee(self):
        return self.employ
instance_Db = DataBase()

def generate_id():
    global employee_id
    employee_id +=1

@app.get("/")
def home():
    return {"message":"welcome "}

@app.post("/employee")
def employees(employ:CreateEmployee):
    for staff in instance_Db.employ:
        if staff.email == employ.email:
            return {"message":f"{employ.email}, {employ.name} exist"}
    global employee_id
    employee_record= Employee(
        name= employ.name,
        email= employ.email,
        department=employ.department,
        id =employee_id,
        hire_at= datetime.utcnow()
    )
    generate_id()
    instance_Db.add_employee(employee_record)
    return {
        "success":True,
        "data":employee_record,
        "message":"employee added succesfully"
    }

@app.get("/all_employee")
def all_employees():
    return instance_Db.employ
@app.get("/employee/{id}")
def get_employee_id(id:int):
    for staff in instance_Db.employ:
        if staff.id == id:
            return {
                "success": True,
                "data": staff
                }
    return{
        "success": False,
        "message": f"employee with the {id} not found"
    }

@app.put("/employee/{id}")
def update_employee(id: int, update_data: EmployeeUpdate):
    for staff in instance_Db.employ:
        if staff.id == id:
            if update_data.name:
                staff.name = update_data.name
            if update_data.email:
                staff.email = update_data.email
            if update_data.department:
                staff.department = update_data.department
            return {
                "success": True,
                "data": staff,
                "message": "Employee updated successfully"
            }
    return {
            "success": False, 
            "message": f"Employee with id {id} not found"
            }
@app.delete("/employee/{id}")
def delete_by_id(id: int):
    for staff in instance_Db.employ:
        if staff.id == id:
            instance_Db.employ.remove(staff)
            return {
                "success" :True,
                "message" : f"Employee with the {id} is deleted"
            }
    return {
        "success": False,
        "message": f"Employee with id {id} not found"
    }
