"""Example of Using pdb Module
The following example shows how pdb can be used to stop the execution of a program at certain points and inspect the values of variables.
"""
import pdb

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

pdb.set_trace()  # Set a breakpoint here
result = add(20, 30)
print("Addition Result:", result)

pdb.set_trace()  # Set another breakpoint here
result = subtract(20, 10)
print("Subtraction Result:", result)

"""When the program execution reaches the pdb.set_trace() line, it will pause and enter the pdb terminal. So, the output of the program will be −

> /tmp/ipython-input-1706780559.py(11)<cell line: 0>()
      9 x = 10
     10 y = 20
---> 11 pdb.set_trace()  # Set a breakpoint here
     12 result = add(x, y)
     13 print("Addition Result:", result)

ipdb> c
Addition Result: 30

ipdb> c
Subtraction Result: 10
Explanation − In the output, you can see that at this terminal, we pressed the c command to continue execution until the next breakpoint. So we get addition result and program paused. Again we pressed c to continue execution and print the subtraction result.
"""