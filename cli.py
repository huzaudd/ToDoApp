from modules import functions
import time

from modules.constants import (
    ADD_CASE,
    SHOW_CASE,
    EDIT_CASE,
    COMPLETE_CASE,
    EXIT_CASE
)

now= time.strftime('%b-%d-%Y, %H:%M:%S')
print("It is,",now)
while True:
    user_action = input("Type add, show, edit, complete or exit:")
    user_action = user_action.strip()

    if user_action.startswith(ADD_CASE):
        todo = user_action[4:] + "\n"
        todos = functions.get_todos()
        todos.append(todo)
        print('todos added', todos)
        functions.write_todos(todos)

    elif user_action.startswith(SHOW_CASE):
        todos = functions.get_todos()
        new_todos = [item.strip('\n') for item in todos]

        for index, item in enumerate(todos):
            item = item.strip('\n')
            row = f"{index + 1}-{item}"
            print(row)

    elif user_action.startswith(EDIT_CASE):
        try:
            todos = functions.get_todos()
            number_aux = user_action[5:]
            number_aux = int(number_aux) - 1

            new_todo = input("Enter new todo: ")
            todos[number_aux] = new_todo + "\n"
            functions.write_todos(todos)
        except ValueError:
            print("your command is not valid")
            continue

    elif user_action.startswith(COMPLETE_CASE):
        try:
            todos = functions.get_todos()
            number = int(user_action[9:])
            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index)
            functions.write_todos(todos)
            print(f"{todo_to_remove} was successfully removed!")
        except IndexError:
            print('There are not so many todos')
            continue
    elif user_action.startswith(EXIT_CASE):
        break

    else:
        print('command is not valid')

print("Bye!")
