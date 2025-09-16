from pydantic import BaseModel
from .person import Person
from typing import Optional

class Employee(Person):
    id: Optional[int] = None 
    salary: int
