"""Using "else" and "finally" Blocks
The "else" block is executed if the code block in the "try" clause does not raise an exception −
"""
try:
   number = int(input("Enter a number: "))
except ValueError as e:
   print(f"Invalid input: {e}")
else:
   print(f"You entered: {number}")
"""Output of the above code varies as per the input given −

Enter a number: bn
Invalid input: invalid literal for int() with base 10: 'bn'
The "finally" block is always executed, regardless of whether an exception occurred or not. It's typically used for clean-up actions, such as closing files or releasing resources −
"""
try:
   file = open('example.txt', 'r')
   content = file.read()
except FileNotFoundError as e:
   print(f"File not found: {e}")
finally:
   file.close()
   print("File closed.")
"""Following is the output of the above code −

File closed."""