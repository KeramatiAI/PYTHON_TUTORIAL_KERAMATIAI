"""
Hierarchy of Built-in Exceptions
The exceptions in Python are organized in a hierarchical structure, with "BaseException" at the top. Here is a simplified hierarchy −

BaseException
SystemExit
KeyboardInterrupt
Exception
ArithmeticError
FloatingPointError
OverflowError
ZeroDivisionError
AttributeError
EOFError
ImportError
LookupError
IndexError
KeyError
MemoryError
NameError
UnboundLocalError
OSError
FileNotFoundError
TypeError
ValueError
---(Many others)---
How to Use Built-in Exceptions
As we already know that built-in exceptions in Python are pre-defined classes that handle specific error conditions. Now, here is a detailed guide on how to use them effectively in your Python programs −

Handling Exceptions with try-except Blocks
The primary way to handle exceptions in Python is using "try-except" blocks. This allows you to catch and respond to exceptions that may occur during the execution of your code.
"""

"""Example

In the following example, the code that may raise an exception is placed inside the "try" block. The "except" block catches the specified exception "ZeroDivisionError" and handles it
"""
try:
   result = 1 / 0
except ZeroDivisionError as e:
   print(f"Caught an exception: {e}")
"""Following is the output obtained −

Caught an exception: division by zero"""