# type validation 
# data validation

# def insert_patient_data(name : str, age : int):
#     # print(name)
#     # print(age)
#     # print('inserted into database')
#     if type(name) == str and type(age) == int:
#         if age < 0:
#             raise ValueError("Age cant be negative")
#         else:
#             print(name)
#             print(age)
#             print('inserted into database')
#     else:
#         raise TypeError('Incorrect data type')
    

    
#     insert_patient_data("nitish","30")
    
#     def update_patient_data(name : str, age : int):
#         if type(name) == str and type(age) == int:
#             print(name)
#             print(age)
#             print('update')
#         else:
#             raise TypeError('Incorrect data type')

# .++++++++++++++++++++++++++++++++++ using pydantic +++++++++++++++++++++++++++++++++++
from pydantic import BaseModel, EmailStr, AnyUrl, Field   #type: ignore
from typing import  List,Dict ,Optional, Annotated

class Patient(BaseModel):
        # name: str = Field(max_length = 20)
        name: Annotated[str, Field(max_length= 50, tile='name of the patient', description='Give the name of the patient in less then 20 chars', examples = ['Nitish', 'Amit'])]
        email : EmailStr
        linkedin_url : AnyUrl
        age : int = Field (gt=0,ge =18)
        # weight : float = Field (gt=0, ge =50)
        weight: Annotated[float, Field(gt=0, strict=True)]
        # married : bool = False
        married : Annotated[bool, Field(default=None, description='Is the patient married or not')]
        allergies : Annotated[Optional[List[str]] , Field(default= None , max_length = 5)]
        contact_details: Dict[str, str]

def insert_patient_data(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print('inserted')


patient_info= {'name' : 'nitish','email' : 'abc.sdhj@gmail.com','linkedin_url':'http://linkedin.com/1322', 'age' : 30 , 'weight' : 75.3, 'contact_details' : {'phone' : '2238463284'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)


def update_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted')


# patient_info= {'name' : 'nitish', 'age' : 30}

patient1 = Patient(**patient_info)

# update_patient_data(patient1)

