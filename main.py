from fastapi import FastAPI, HTTPException
from models.employee import Employee
from typing import Any
from db.db_utils import (
    add_employee, get_all_employees, delete_employee_by_id,
    get_median_age, get_median_salary
)

app = FastAPI(title="Employee Management API")

@app.post("/employee", status_code=200)
def create_employee(emp: Employee):
    emp_id = add_employee( emp.first_name, emp.last_name, int(emp.age), float(emp.salary))
    return {"message": "created", "id": emp_id}

@app.get("/employees", response_model=list[Employee])
def list_employees():
    return get_all_employees()

@app.delete("/employee/{emp_id}")
def delete_employee(emp_id: int):
    deleted = delete_employee_by_id(emp_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="employee not found")
    return {"message": "deleted", "id": emp_id}

@app.get("/stats/median-age")
def median_age():
    return {"median_age": get_median_age()}

@app.get("/stats/median-salary")
def median_salary():
    return {"median_salary": get_median_salary()}
