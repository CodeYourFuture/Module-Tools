imran = {
    "name": "Imran",
    "age": 22,
    "preferred_operating_system": "Ubuntu",
}

eliza = {
    "name": "Eliza",
    "age": 34,
    "preferred_operating_system": "Arch Linux",
}


print(imran["name"])
print(imran["address"])

# TASK 5:
# This code contains some untyped objects.
# Try checking it with mypy before running the code and predict what you think will happen when you run the code.
# Mypy shows no issues, because there are no issues with types definitions and syntax. only the main data types
# are being checked - dictionaries, but not the values of their inner components/elements.
# Prediction:
# I believe print(imran["address"]) will throw a key error, because there's no 'address' as key in imran dictionary.
# Can you explain what actualy happens?
# As predicted, `KeyError: 'address'` is thrown.
