from pydantic import BaseModel #type: ignore


class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    gender: str ='Male'
    age: int
    address: Address

address_dict = {'city':'jaipur' , 'state': 'rajasthan' , 'pin': '331803'}

address1 = Address(**address_dict)

patient_dict = {'name': "kumar" ,'age': '45', 'address': address1}

patient1 = Patient(**patient_dict)

# temp = patient1.model_dump()
# temp = patient1.model_dump(include=['name', 'gender'])
# temp = patient1.model_dump(exclude=['name', 'gender'])
# temp = patient1.model_dump(exclude={'address':['state']})
temp = patient1.model_dump(exclude_unset=True)


# temp = patient1.model_dump_json()
print(temp)
print(type(temp))