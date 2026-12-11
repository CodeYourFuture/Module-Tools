imran = {
  "name": "Imran",
  "age": 22,
  "preferred_operating_system": OperatingSystem.UBUNTU,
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
# Prediction:
## Prediction: it prints "Imran", then crashes on imran["address"] because there is no address.
# Can you explain what actualy happens?
# It prints "Imran", then crashes with KeyError: 'address'.
# mypy said "Success" and did not catch it, because for mypy a dictionary can hold any keys,
# so it can't know that "address" is missing.
