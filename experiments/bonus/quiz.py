
import json
import random

with open("questions.json", "r") as file:
    data = json.load(file)

indexes = list(range(len(data)))
random.shuffle(indexes)


def display_questions(alternatives):
    for index, item in enumerate(alternatives):
        print(f"{index} - {item}")


user_answers = []
correct_answers = []

for current_index, index in enumerate(indexes):
    question = data[index]

    print(question["question"])
    display_questions(question["alternatives"])

    answer = int(input("Choose the correct option: "))

    user_answers.append(answer)
    correct_answers.append(question["correct_answer"])

    if answer == question["correct_answer"]:
        print("Well done!")
    else:
        print("Oops, you need to study more!")


print("\n--- QUIZ SUMMARY ---")

print(user_answers)
print(correct_answers)
print('indexes',indexes)

for current_index, index in enumerate(indexes):
    question = data[index]

    correct_answer = question["correct_answer"]
    user_answer = user_answers[current_index]

    if user_answer == correct_answer:
        print(
            f"{current_index + 1} - Correct - "
            f"{question['alternatives'][correct_answer]}"
        )
    else:
        print(
            f"{current_index + 1} - Incorrect - "
            f"Correct answer: {question['alternatives'][correct_answer]} "
            f"| Your answer: {question['alternatives'][user_answer]}"
        )
