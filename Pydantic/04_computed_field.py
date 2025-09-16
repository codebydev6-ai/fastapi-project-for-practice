from pydantic import BaseModel, EmailStr, computed_field #type: ignore
from typing import List, Dict, Optional, Annotated
#  in computerd field valued does not provided by user its value provided to calculate all fields and  generate computed calculate field value
class Patient(BaseModel):
    name:str
    email: EmailStr
    age: int
    weight : float   # kg
    height: float    # meters
    married : bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round((self.weight/self.height**2),2)
        return bmi
   

def update_patient_data(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("BMI", patient.bmi)
    print('update') 

patient_info = {'name' : 'nitish', 'email' : 'abc@gmail.com', 'age' : '67', 'weight' : 75.20,'height': 1.72 ,'married':True, 'allergies' : ['pollen', 'dust'], 'contact_details':{'phone':'5467898765','emergency' : '2627848389'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)