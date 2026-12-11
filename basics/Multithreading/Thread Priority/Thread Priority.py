"""
In Python, currently thread priority is not directly supported by the threading module. unlike Java, Python does not support thread priorities, thread groups, or certain thread control mechanisms like destroying, stopping, suspending, resuming, or interrupting threads.


Even thought Python threads are designed simple and is loosely based on Java's threading model. This is because of Python's Global Interpreter Lock (GIL), which manages Python threads.

However, you can simulate priority-based behavior using techniques such as sleep durations, custom scheduling logic within threads or using the additional module which manages task priorities.
"""