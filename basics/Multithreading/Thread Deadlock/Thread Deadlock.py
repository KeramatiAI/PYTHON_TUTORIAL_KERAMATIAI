"""
A deadlock may be described as a concurrency failure mode. It is a situation in a program where one or more threads wait for a condition that never occurs. As a result, the threads are unable to progress and the program is stuck or frozen and must be terminated manually.

Deadlock situation may arise in many ways in your concurrent program. Deadlocks are never not developed intentionally, instead, they are in fact a side effect or bug in the code.

Common causes of thread deadlocks are listed below −

A thread that attempts to acquire the same mutex lock twice.

Threads that wait on each other (e.g. A waits on B, B waits on A).

When a thread that fails to release a resource such as lock, semaphore, condition, event, etc.

Threads that acquire mutex locks in different orders (e.g. fail to perform lock ordering).
"""