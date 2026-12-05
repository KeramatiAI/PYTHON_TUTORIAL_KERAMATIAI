"""Accessing the Main Thread
The threading module in Python provides functions to access the threads. Here are the key functions −

threading.current_thread(): This function returns a threading.Thread instance representing the current thread.
threading.main_thread(): Returns a threading.Thread instance representing the main thread.
Example
The threading.current_thread() function returns a threading.Thread instance representing the current thread. Here is an example.
"""
import threading

name = 'Tutorialspoint'
print('Output:', name)
print(threading.current_thread())
"""It will produce the following output −

Output: Tutorialspoint
<_MainThread(MainThread, started 140260292161536)> """