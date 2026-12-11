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
# Mypy shows no issues because it considers `imran` as a plain `dict[str, object]`.
# While mypy still checks that the key is a `str`, a plain `dict` loses track of the specific set of keys
# that exist in the dictionary, so mypy treats `imran["address"]` as a valid `str` key lookup and cannot catch the missing key statically.
# Prediction:
# I believe print(imran["address"]) will throw a key error, because there's no 'address' as key in imran dictionary.
# Can you explain what actualy happens?
# As predicted, `KeyError: 'address'` is thrown.
