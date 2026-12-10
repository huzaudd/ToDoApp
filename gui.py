from modules import functions, constants
import FreeSimpleGUI as sg

label =  sg.Text("Type in a to-do")
todos =functions.get_todos()
input_box= sg.Input("Enter a new todo", key=constants.TO_DO_INPUT_KEY)
button_add = sg.Button('Add', key=constants.ADD_CASE)
list_box= sg.Listbox(values= todos, key=constants.LIST_KEY, enable_events= True, size=[45,10])
button_edit = sg.Button('Edit', key=constants.EDIT_CASE)
button_complete = sg.Button('Complete', key=constants.COMPLETE_CASE)

layout = [
    [label],
    [input_box, button_add],
    [list_box, button_edit],
    [button_complete]
]
window = sg.Window('My To-do App',
                   layout,
                   font=('Helvetica',20))


def update_screen():
    window[constants.LIST_KEY].update(values=todos)
    window[constants.TO_DO_INPUT_KEY].update(value='Enter a new todo')

while True:
    event, values = window.read()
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
            index_to_remove = todos.index(selected_todo)
            todos.pop(index_to_remove)
            functions.write_todos(todos)
            update_screen()
        case constants.LIST_KEY:
            window[constants.TO_DO_INPUT_KEY].update(value=values[constants.LIST_KEY][0].strip())

        case 'Quit' | sg.WINDOW_CLOSED :
            break


window.close()