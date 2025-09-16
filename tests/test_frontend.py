import subprocess
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By



@pytest.fixture(scope = "session")
def driver():
   
    app_process = subprocess.Popen(
        ["streamlit", "run", "streamlit_app.py"]
        )

    
    time.sleep(2)

    driver = webdriver.Chrome()
    yield driver
    driver.quit()

    
    app_process.terminate()
    app_process.wait()

def test_title(driver):
    driver.get("http://localhost:8501")

    time.sleep(1)

    h1 = driver.find_element(By.TAG_NAME, "h1")
    assert h1.text.strip() == "Employee Management System"

def test_add_new_employee_header(driver):
    driver.get("http://localhost:8501")
    time.sleep(2)
    header = driver.find_element(By.XPATH, "//h2[contains(., 'Add new Employee')]")
    assert header.is_displayed()

def test_input_fields_exist(driver):
    driver.get("http://localhost:8501")
    time.sleep(2)
    first_input = driver.find_element(By.XPATH, "//label[contains(., 'First name')]")
    last_input = driver.find_element(By.XPATH, "//label[contains(., 'Last name')]")
    age_input = driver.find_element(By.XPATH, "//label[contains(., 'Age as of 2025')]")
    salary_input = driver.find_element(By.XPATH, "//label[contains(., 'Salary')]")

    assert first_input.is_displayed()
    assert last_input.is_displayed()
    assert age_input.is_displayed()
    assert salary_input.is_displayed()

def test_add_button_exists(driver):
    driver.get("http://localhost:8501")
    time.sleep(2)
    button = driver.find_element(By.XPATH, "//button[contains(., 'Add New Employee')]")
    assert button.is_displayed()

def test_all_employees_header(driver):
    driver.get("http://localhost:8501")
    time.sleep(2)
    header = driver.find_element(By.XPATH, "//h2[contains(., 'All Employees')]")
    assert header.is_displayed()

def test_delete_section_header(driver):
    driver.get("http://localhost:8501")
    time.sleep(2)
    header = driver.find_element(By.XPATH, "//h2[contains(., 'Delete an Employee by ID')]")
    assert header.is_displayed()