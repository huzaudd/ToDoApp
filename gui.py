from modules import functions, constants
import FreeSimpleGUI as sg
import time
import os

if not os.path.exists(constants.FILE_PATH):
    with open(constants.FILE_PATH,"w") as file:
        pass

sg.theme("Black")
label =  sg.Text("Type in a to-do")
todos =functions.get_todos()
input_box= sg.Input("Enter a new todo", key=constants.TO_DO_INPUT_KEY)
button_add = sg.Button('Add', key=constants.ADD_CASE)
list_box= sg.Listbox(values= todos, key=constants.LIST_KEY, enable_events= True, size=[45,10])
button_edit = sg.Button('Edit', key=constants.EDIT_CASE,  enable_events= True,  disabled=True)
button_complete = sg.Button('Complete',  enable_events= True,  key=constants.COMPLETE_CASE, disabled=True)
exit_button = sg.Button('Exit', key=constants.EXIT_CASE)
label_date_and_time= sg.Text("", key=constants.TIME_KEY)

layout = [
    [label_date_and_time],
    [label],
    [input_box, button_add],
    [list_box, button_edit, button_complete],
    [exit_button]
]
window = sg.Window('My To-do App',
                   layout,
                   font=('Helvetica',20))


def update_screen():
    window[constants.LIST_KEY].update(values=todos)
    window[constants.TO_DO_INPUT_KEY].update(value='Enter a new todo')

while True:
    event, values = window.read(timeout=200)

    if event in (sg.WINDOW_CLOSED, constants.EXIT_CASE):
        break

    window[constants.TIME_KEY].update(value=time.strftime("%b %d, %Y %H:%M:%S "))


    match event:
        case constants.ADD_CASE :
            new_todos = values[constants.TO_DO_INPUT_KEY] + '\n'
            todos.append(new_todos)
            functions.write_todos(todos)
            update_screen()
        case constants.EDIT_CASE:
            selected_todo = values[constants.LIST_KEY][0]
            new_inserted_todo = values[constants.TO_DO_INPUT_KEY] + '\n'
            index_to_change= todos.index(selected_todo)
            todos[index_to_change] = new_inserted_todo
            functions.write_todos(todos)
            update_screen()
        case constants.COMPLETE_CASE:
            selected_todo = values[constants.LIST_KEY][0]
            todos.remove(selected_todo)
            functions.write_todos(todos)
            update_screen()
        case constants.LIST_KEY:
            selected = values[constants.LIST_KEY]
            if not selected:  # cheie: când lista este goală nu actualizați butonul
                window[constants.EDIT_CASE].update(disabled=True)
                window[constants.COMPLETE_CASE].update(disabled=True)
                continue
            window[constants.TO_DO_INPUT_KEY].update(value=selected[0].strip())
            window[constants.EDIT_CASE].update(disabled=False)
            window[constants.COMPLETE_CASE].update(disabled=False)

        case 'Quit' :
            break


window.close()