today_date = input("Enter today's date: ")
first_message = input('how do you rate your mood today from 1 to 10?')
second_message = input('let your thought flow:')

with open(f"journal/{today_date}.txt", "w") as file:
    file.write(first_message + 2 * "\n")
    file.write(second_message)
