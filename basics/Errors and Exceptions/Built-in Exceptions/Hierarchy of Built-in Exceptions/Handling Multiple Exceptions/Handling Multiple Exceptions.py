"""Handling Multiple Exceptions
You can handle multiple exceptions by specifying them in a tuple within the "except" block as shown in the example below −
"""
try:
   result = int('abc')
except (ValueError, TypeError) as e:
   print(f"Caught a ValueError or TypeError: {e}")
"""Output of the above code is as shown below −

Caught a ValueError or TypeError: invalid literal for int() with base 10: 'abc'"""