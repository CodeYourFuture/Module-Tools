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
# Prediction: it will return 11
# What actually happens and why: The / operator in Python always returns a float, so the result appears as 11.0 instead of 11. We can use floor division (//) to return an integer in this case

print(half("22"))
# Prediction: it will return "2"
# What actually happens and why: We get a type error (TypeError: unsupported operand type(s) for /: 'str' and 'int') because we are trying to divide a string by an integer

print(double(22))
# Prediction: it will return 44
# What actually happens and why: it did return 44 as expected, as there were no type errors

print(double("22"))
# Prediction: it will return "2222"
# What actually happens and why: It returned 2222 as expected, because multiplying a string in python repeats that string a number of times equal to the integer value 

print(second(22))
# Prediction: it will give an error
# What actually happens and why: TypeError. Python cannot access elements of a number with square brackets

print(second(0x16))
# Prediction: it will give an error
# What actually happens and why: Same as above. Hexadecimal numbers are treated as integers and Python cannot access them with square brackets

print(second("22"))
# Prediction: it will return the second string character "2"
# What actually happens and why: it returned the second character in the original string as expected.
