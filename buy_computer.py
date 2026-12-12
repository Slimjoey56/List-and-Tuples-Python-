"""Building a list with append(), driven by a numbered menu.

This first version hard-codes every option. advance_buy_computer.py replaces the
if/elif chain with a list lookup.
"""

MENU = """Please add options from the list below:
1:\tcomputer
2:\tmonitor
3:\tkeyboard
4:\tmouse
5:\tmouse mat
6:\thdmi cable
0:\tto finish"""

current_choice = "-"
computer_parts = []

while current_choice != "0":
    # Compare against a set: "in '123456'" would also accept "12" or "".
    if current_choice in {"1", "2", "3", "4", "5", "6"}:
        print(f"Adding {current_choice}")
        if current_choice == "1":
            computer_parts.append("computer")
        elif current_choice == "2":
            computer_parts.append("monitor")
        elif current_choice == "3":
            computer_parts.append("keyboard")
        elif current_choice == "4":
            computer_parts.append("mouse")
        elif current_choice == "5":
            computer_parts.append("mouse mat")
        elif current_choice == "6":
            computer_parts.append("hdmi cable")
    else:
        print(MENU)

    current_choice = input()

print(computer_parts)
