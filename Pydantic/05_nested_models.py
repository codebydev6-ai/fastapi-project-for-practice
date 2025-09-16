#  in pydantic we user one field in an another field the its called nested models
from pydantic import BaseModel  # type: ignore


class Address(BaseModel):
    city: str
    state: str
    pin : int

class Patient(BaseModel):
    
    name: str
    gender: str
    age : int
    address: Address

address_dict ={'city': 'jaipur' , 'state': 'rajasthan', 'pin' : '331803' }

address1 = Address(**address_dict)  # ** is use for unpack address dict

patient_dict = {'name' : 'rohit', 'gender': 'male', 'age' : '30', 'address': address1}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.pin)
print(patient1.address.city)


# Better organization of related data (e.g., vitals, address, insurance)
# Reusability: Use vitals in multiple models(e.g., patient, medical Record)
# Readability: Easier for developers and API consumers to understand 
# Validation: Nested models are validated automatically-no extra work needed
