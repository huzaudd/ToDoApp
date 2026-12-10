from modules import functions
import FreeSimpleGUI as sg

label =  sg.Text("Type in a to-do")
input_box= sg.InputText("Enter a todo")
button = sg.Button('Add a to-do')

layout = [
    [label],
    [input_box],
    [button]
]
window = sg.Window('My To-do App',layout)
window.read()

window.close()