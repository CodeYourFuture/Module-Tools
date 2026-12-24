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


#print(imran["name"])
#print(imran["address"])
print(imran.get("name"))
print(imran.get("address"))

# TASK 5:
# This code contains some untyped objects.
# Try checking it with mypy before running the code and predict what you think will happen when you run the code.
#
# Prediction:
# Error because address isn't a key
# Can you explain what actualy happens?
# No errors from mypy. Used .get() instead so if the key doesn't exist it returns none instead of error.
