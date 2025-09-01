"""
A countdown timer is a simple but useful
application that counts down from a given time and notifies
the user when the time reaches zero. This project enhances
understanding of loops, time-based execution, and user
input handling in Python.
This project covers the step-by-step implementation of a
countdown timer, handling user input, implementing a
countdown loop, and displaying the remaining time
dynamically.

Key Concepts of Countdown Timer in Python

Time Handling:

- Using the time module to introduce delays
- Tracking elapsed time effectively

User Input Handling:

- Taking user input for countdown duration
- Validating user input

Loops and Conditional Statements:

- Using a while loop to decrement the timer
- Printing the remaining time dynamically
"""


import time

timer = int(input("Enter countdown time in seconds: "))

while timer > 0:
    print(f"Time left: {timer}s", end="\r")
    time.sleep(1)
    timer -= 1

print("Time up!")


