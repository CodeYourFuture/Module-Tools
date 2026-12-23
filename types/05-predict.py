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
#
# Prediction: It will print Imran, then raise a KeyError for the missing address.
#
# Can you explain what actually happens?
# I got Imran, then a KeyError. There is no address key in the dictionary.
# Mypy sees a dictionary with string keys, so it does not check which keys exist.
#
