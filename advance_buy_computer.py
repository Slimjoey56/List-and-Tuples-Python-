"""Improved parts picker: the menu is generated from a list, and choosing an
item that is already in the basket removes it (a toggle).
"""

available_parts = [
    "computer",
    "monitor",
    "keyboard",
    "mouse",
    "mouse mat",
    "hdmi cable",
    "dvd drive",
]

# Valid inputs are the strings "1" to "n", generated so they always match the list.
valid_choices = [str(i) for i in range(1, len(available_parts) + 1)]

current_choice = "-"
computer_parts = []

while current_choice != "0":
    if current_choice in valid_choices:
        chosen_part = available_parts[int(current_choice) - 1]
        if chosen_part in computer_parts:
            print(f"Removing {chosen_part}")
            computer_parts.remove(chosen_part)
        else:
            print(f"Adding {chosen_part}")
            computer_parts.append(chosen_part)
        print(f"Your list now contains: {computer_parts}")
    else:
        print("Please add options from the list below (0 to finish):")
        for number, part in enumerate(available_parts, start=1):
            print(f"{number}:\t{part}")

    current_choice = input()

print(computer_parts)
