def double(number):
    return number * 3


print(double(10))

# TASK 3:
# Read the code and see if you can find any bugs.
# Write down what the bug is, and how would you fix it?
# First of all, the function name is double, which would expect to double the number, but in the return statement
# the number value is being tripled.
# Also there's no check if the argument for the parameter `number` is really a number.
# It can give different unwanted outputs if the `str` or `bool`, or even a complex data type value would be given as an argument.
# For example, string would be concatenated 3 times, boolean would be evaluated as 0 or 1, list would be extended 3 times by itself,
# dictionary would throw an `TypeError`, etc.
# Are there multiple ways you could fix it?
# Yes they are, first of all the multiplication should be with number 2, not 3.
# Then we can check if the number value is int or float, and proceede with the function, or raise a Type error
#  if not.
#  We could also use type hints in the function definition:
#  `def double(number: float) -> float:`
#  Note that Python does not enforce type hints at runtime — if a caller passes a string,
#  Python will still run the function and repeat the string unless there is also a runtime check.
#  Type hints instead allow static type checkers like mypy to catch the bug before running the code.
#  Also, we could take into consideration that the function want's to triple the value, not double, so, maybe
#  we should change the function name to `def triple(number):`.
