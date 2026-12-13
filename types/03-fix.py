def double(number):
    return number * 3

print(double(10))

# TASK 3:
# Read the code and see if you can find any bugs.
# Write down what the bug is, and how would you fix it?
# Are there multiple ways you could fix it?
#Answers
# Bug: the function is called double, but it multiplies by 3, so double(10) gives 30, not 20.
# Fix 1: change the code to `return number * 2` (if the name is right).
# Fix 2: rename the function to `triple` (if the code is right).
# A type checker can't find this bug, because all the types are correct.