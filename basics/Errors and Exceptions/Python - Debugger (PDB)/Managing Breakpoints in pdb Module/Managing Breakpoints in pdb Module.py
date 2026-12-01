"""Managing Breakpoints in pdb Module
We already saw how to set breakpoints using the pdb.set_trace() function. While working on large applications, we often set multiple breakpoints in different parts of the code. So it is important properly manage these breakpoints. Here are few commands that you can use to manage breakpoints in pdb −

break − The break command is used to set a breakpoint at any line number from the pdb prompt. For example, break main.py:9 will set a breakpoint at line number 9 in the main.py file.
disable − The disable command is used to disable a specific breakpoint by its number. For example, disable 1 will disable the breakpoint with number 1.
enable − The enable command is used to enable the breakpoint that was disabled by disable command. For example, enable 1 will enable the breakpoint with number 1.
clear − The clear command is used to remove a breakpoint by its number. For example, clear 1 will remove the breakpoint with number 1.
Here is an example that demonstrates how to manage breakpoints in pdb −
"""
import pdb
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b

pdb.set_trace()             # Set a breakpoint here
result1 = multiply(10, 20)

result2 = divide(10, 0)
print("Multiplication Result:", result1)

print("Division Result:", result2)
"""In the code, we set a breakpoint using the pdb.set_trace() function. When the program reaches this line, it will pause and enter the pdb session. The output of the program will be −

None
> /tmp/ipython-input-2031724579.py(7)<cell line: 0>()
      5     return a / b
      6 
----> 7 pdb.set_trace()             # Set a breakpoint here

ipdb> break main.py:8 
Breakpoint 1 at /tmp/ipython-input-2031724579.py:8
ipdb> break
Num Type         Disp Enb Where
1   breakpoint   keep yes at /tmp/ipython-input-2031724579.py:8
ipdb> disable 1
Disabled breakpoint 1 at /tmp/ipython-input-2031724579.py:8
ipdb> enable 1
Enabled breakpoint 1 at /tmp/ipython-input-2031724579.py:8
Explanation − In the output, you can see that we used the break command at terminal to set a breakpoint at line number 8. Then we displayed the list of breakpoints using the break command without any arguments. After that, we disabled the breakpoint using the disable command and then enabled it again using the enable command."""