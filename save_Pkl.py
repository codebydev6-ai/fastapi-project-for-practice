import pickle

# A sample Python dictionary
data = {
    "name": "Alice",
    "age": 25,
    "city": "Mumbai"
}

# Save it to a .pkl file
with open("sample.pkl", "wb") as file:
    pickle.dump(data, file)

print("✅ sample.pkl file created successfully.")