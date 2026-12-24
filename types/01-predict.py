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
# Prediction: Will return 11 because 22 divided by 2 is 11
# What actually happens and why: prints 11 because 22/2 = 11.

print(half("22"))
# Prediction: Would give an error because numeric operation cannot be done on a String
# What actually happens and why: error because function is expecting a number

print(double(22))
# Prediction: Would return 44 because 22 x 2 is 44
# What actually happens and why: Printed out 44.

print(double("22"))
# Prediction: Would give an error because numeric operation cannot be done on a String 
# What actually happens and why: '2222'. Multiplied the string by the number 

print(second(22))
# Prediction: Cannot use index on an integer so error
# What actually happens and why: Int is not subscriptable

print(second(0x16))
# Prediction: Index cannot be used on an integer or mixed type so error
# What actually happens and why: Int is not subscriptable

print(second("22"))
# Prediction: Will return 2
# What actually happens and why: Returned 2 because 2 is the second character in the string 22
