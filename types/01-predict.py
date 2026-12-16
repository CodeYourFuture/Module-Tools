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
# Prediction:it will print 11
# What actually happens and why:/ returns a float and it prints 11.0

print(half("22"))
# Prediction:will give an error
# What actually happens and why:Python can’t divide a string by 2

print(double(22))
# Prediction:will print 44
# What actually happens and why:it prints 44 because 22 is an integer

print(double("22"))
# Prediction:it will print 2222
# What actually happens and why:repeats the whole string twice

print(second(22))
# Prediction:will give an error
# What actually happens and why:I can’t use [1] to get one of its digits

print(second(0x16))
# Prediction:will give the same error as second(22)
# What actually happens and why:it’s still an integer, so [1] gives the same error

print(second("22"))
# Prediction:it will print 2
# What actually happens and why:Python starts counting positions at 0, so the first character is at [0]
