"""Post-Mortem Debugging with pdb Module
The post-mortem debugging refers to the process of analyzing a program after it has crashed or reached an exception state. The pdb module can be used to perform post-mortem debugging using the pdb.post_mortem() function. You can call this function inside any exception handler at any point in your code.

The pdb.post_mortem() function takes the traceback object as an argument, you can get it using the sys.exc_info() function. Here is an example that demonstrates how to use the pdb.post_mortem() function for post-mortem debugging −
"""
import pdb
import sys


def calculate_inverse(x):
    print(f"Calculating inverse for {x}:")
    result = 1 / x
    print(result)


try:
    calculate_inverse(10)
    calculate_inverse(0)  # This will raise error

except Exception:
    # This block is executed only after an exception (crash) occurs.
    print("\n An exception occurred! Starting post-mortem debugging... ")

    # Get the traceback object of the exception
    extype, exvalue, tb = sys.exc_info()

    # Launch the post-mortem debugger
    pdb.post_mortem(tb)
"""In this example, the calculate_inverse() function is used to calculate the inverse of zero. This will create a ZeroDivisionError exception. When the exception occurs, the program will enter the except block. Here we call the pdb.post_mortem(tb) function to start the post-mortem debugging session. The output of the program will be −"""
"""
Calculating inverse for 10:
0.1
Calculating inverse for 0:

 An exception occurred! Starting post-mortem debugging... 
> /tmp/ipython-input-1016125975.py(6)calculate_inverse()
      4 def calculate_inverse(x):
      5     print(f"Calculating inverse for {x}:")
----> 6     result = 1 / x
      7     print(result)
      8 

ipdb> p x
0"""
"""
Explanation − In the output, you can see that the program has paused at the line where the exception occurred. We printed the value of the variable x using the p command. We will get clear idea that the program crashed because we tried to divide by zero.
"""