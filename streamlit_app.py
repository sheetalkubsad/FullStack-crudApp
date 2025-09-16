
import streamlit as st
import pandas as pd
import requests 

API_BASE = "http://localhost:8000"
st.title("Employee Management System")



#-------
st.header("Add new Employee")

first_name = st.text_input("First name:" , " ")
last_name = st.text_input("Last name:", " ")
age = st.number_input("Age as of 2025:" )
salary = st.number_input(" Salary:")

if st.button("Add New Employee"):
    payload = {
        "first_name": first_name.strip(),
            "last_name": last_name.strip(),
            "age": int(age),
            "salary": float(salary),
    }
    if not payload["first_name"] or not payload["last_name"]:
        st.error("First name and last name are required.")
    else:
        res = requests.post(f"{API_BASE}/employee",json = payload)

    if res.status_code == 200:
        st.success(f"{res.json().get('message', 'created')} (id={res.json().get('id')})")
        
    else:
        st.error(f"Failed to create (status {res.status_code})")

#  -------------

st.header("All Employees")
res = requests.get(f"{API_BASE}/employees")
if res.status_code == 200:
    data = pd.DataFrame(res.json())
else:
    data = pd.DataFrame([])

if data.empty:
    st.info("No employees found")
else:
    st.dataframe(data)

# -------

res = requests.get(f"{API_BASE}/stats/median-age")
if res.status_code == 200:
    st.metric("Median Age",res.json().get("median_age"))
else:
    st.info("--")

#-----
res = requests.get(f"{API_BASE}/stats/median-salary")
if res.status_code == 200:
    st.metric("Median Salary",res.json().get("median_salary"))
else:
    st.info("--")

# -----
st.header("Delete an Employee by ID")
emp_ids = data["id"].tolist() if not data.empty and "id" in data.columns else []
selected_id = st.selectbox("Select ID to delete", options=emp_ids, placeholder="Choose an ID")
if st.button("Delete Selected Employee", disabled=(len(emp_ids) == 0)):
    if not selected_id:
        st.warning("Pick an employee ID first.")
    else:
        res = requests.delete(f"{API_BASE}/employee/{selected_id}")
        if res.status_code == 200:
            st.success(f"Deleted employee id={res.json().get('id')}")
            
        elif res.status_code == 404:
            st.warning("Employee not found.")
        else:
            st.error(f"Delete failed")
            st.code(data, language="json")