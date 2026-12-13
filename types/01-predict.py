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
# Prediction: 11
# What actually happens and why: prints 11.0. Dividing with / always gives a decimal (float).

#print(half("22"))
# Prediction: an error
# What actually happens and why: TypeError. "22" is text, and you can't divide text by a number.

print(double(22))
# Prediction: 44
# What actually happens and why: prints 44. A number times 2.

print(double("22"))
# Prediction: 44
# What actually happens and why: prints 2222. Text times 2 repeats the text twice.
# No error, but probably not what we wanted: a "subtly wrong" result.

#print(second(22))
# Prediction: an error
# What actually happens and why: TypeError. A number has no items, so 22[1] doesn't work.

#print(second(0x16))
# Prediction: an error
# What actually happens and why: TypeError. 0x16 is just 22 written in hex, so it's still a number.

print(second("22"))
# Prediction: 2
# What actually happens and why: prints 2. Text has items (characters), and [1] is the second one.

# My opinion: half("hello") and double("hello") should give an error, because these functions
# are meant for numbers. second(0x16) should treat it as a number (22), because that's what it is.
