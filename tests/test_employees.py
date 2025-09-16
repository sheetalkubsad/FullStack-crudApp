import pytest
from models.person import Person
from models.employee import Employee
from pydantic import ValidationError


def test_person_fields():
    p = Person(first_name="Chandler", last_name="Bing", age=32)
    assert p.first_name == "Chandler"
    assert p.last_name == "Bing"
    assert p.age == 32

def test_employee_fields():
    p = Person(first_name="Chandler", last_name="Bing", age=32)
    e = Employee(**p.model_dump(), salary = 100000)
    assert isinstance(e,Employee)
    assert isinstance(e, Person) # checking inheritance
    assert e.id is None
    assert e.salary == 100000

def test_person_type_validation():
    with pytest.raises(ValidationError):
        Person(first_name="C", last_name="B", age="thirty-two") 

def test_missing_field_validation():
    with pytest.raises(ValidationError):
        Employee(last_name = "B", age = 32)
    