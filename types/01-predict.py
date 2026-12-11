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
# Prediction:
# The half of 22 will be printed out as a float 11.0
# What actually happens and why:
# It happened as predicted. When dividing in Python with `/`, the result is always a float,
# even if there's no remainder.

# print(half("22"))
# Prediction:
# There will be a type error, because the expected type of the argument is a number (float or int),
# so when division by 2 will be executed, there will be an error saying it cannot be done between a str and int.
# What actually happens and why:
# It happens as predicted: `TypeError: unsupported operand type(s) for /: 'str' and 'int'`

print(double(22))
# Prediction:
# The print out will be 44 as a result of multiplying 22 by 2 (doubling).
# What actually happens and why:
# It happened as predicted.

print(double("22"))
# Prediction:
# The result will be a string "2222", because multiplying is supported for strings if they are multiplied by an integer.
# The result will be the repeated string by int value times, in this case '22' * 2 = '2222'.
# What actually happens and why:
# It happened as predicted.

# print(second(22))
# Prediction:
# This will result in a type error, because an integer is not a collection, and therefore cannot be accessed
# by indexing.
# What actually happens and why:
# It happened as predicted: `TypeError: 'int' object is not subscriptable`.

# print(second(0x16))
# Prediction:
# Similar as the previous example - the hexadecimal number is still a number and is saved as a value of an integer.
# There will be, again, a type error because integer cannot be accessed by indexing.
# What actually happens and why:
# It happened as predicted: `TypeError: 'int' object is not subscriptable`

print(second("22"))
# Prediction:
# It will print out second element (character) of the string, that is '2'.
# What actually happens and why:
# It happened as predicted.
