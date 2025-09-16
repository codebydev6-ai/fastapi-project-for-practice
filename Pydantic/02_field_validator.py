from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator  #type: ignore
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name:str
    email: EmailStr
    age: int
    weight : float
    married : bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']
        # abc@gamil.com
        domain_name= value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    

    # field validator 2 modes me operate krta hai  one is before mode and second is after mode 

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls , value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('age should be in between 0 and 100')


def update_patient_data(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('update')

patient_info= {'name': 'nitish', 'email' : 'abc@hdfc.com', 'age':'30', 'weight':75.3 ,'married': True, "allergies" :['pollen', 'dust'],
               'contact_details': {'phone':' 2355345234'}}

patient1 = Patient(**patient_info)   # validation - > type coerction

update_patient_data(patient1)