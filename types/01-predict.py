def half(value):
    return value / 2

def double(value):
    return value * 2

def second(value):
    return value[1]

# TASK 1:
# 1. Predict what you think will happen with each of the following functions
# 2. Then, test it, and explain in your own words what is actually happening and why
# (feel free to comment out lines if you think they cause errors or crashes while testing)

print(half(22))
# Prediction: 11.0
# What actually happens and why: 22 divided by 2 is 11, and / returns a float.

# print(half("22"))
# Prediction: TypeError
# What actually happens and why: Python can't divide a string by an integer.

print(double(22))
# Prediction: 44
# What actually happens and why: Multiplying the integer by 2 gives 44.

print(double("22"))
# Prediction: 2222
# What actually happens and why: Multiplying a string by 2 repeats it twice.

# print(second(22))
# Prediction: TypeError
# What actually happens and why: An integer has no second character to look up.

# print(second(0x16))
# Prediction: TypeError
# What actually happens and why: Hex is another way to write the integer 22, which still can't be indexed.

print(second("22"))
# Prediction: 2
# What actually happens and why: Index 1 gives the second character, which is the string "2".
