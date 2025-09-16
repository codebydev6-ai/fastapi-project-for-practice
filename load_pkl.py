import pickle

# Load the previously saved .pkl file
with open("sample.pkl", "rb") as file:
    loaded_data = pickle.load(file)

print("📦 Loaded data from pickle file:")
print(loaded_data)
