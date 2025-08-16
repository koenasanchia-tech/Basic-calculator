Python 3.13.6 (tags/v3.13.6:4e66535, Aug  6 2025, 14:36:00) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> # Simple Calculator
>>>
>>> # Get numbers from the user
>>> number1 = input("Enter the first number:")
Enter the first number:10
>>> number2 = input("Enter the second number:")
Enter the second number:5
>>> # Get the operation from the user
>>> operation = input("Enter an operation(+,-,*,/,):")
Enter an operation(+,-,*,/,):+
>>> # Do the calculation
>>> if operation == "+":
...     result = number1 + number2
...     elif operation == "-":
...         result = number1 - number2
...         elif operation == "*":
...             result = number1 * number2
...             elif operation == "/":
...                 result = number1 / number2
...                 else:
...                     result = "Invalid operation"
...