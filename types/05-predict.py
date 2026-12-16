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
# Prediction:# I think it will print Imran first
#
# Can you explain what actualy happens?
#mypy says there are no issues. It knows the keys are strings,so it accepts "address" as a key to look up.
# When I run the code, Python prints Imran, then raises KeyError
