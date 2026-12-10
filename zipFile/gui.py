from experiments.zip_creator import make_archive
import FreeSimpleGUI as sg

CHOSE_KEY = 'choose'
DESTINATION_KEY = 'destination'
SUBMIT_BUTTON = 'submit'
OUTPUT_KEY = 'output'

label1 = sg.Text('Select files to compress')
input1 = sg.Input(key=CHOSE_KEY, enable_events=True)
choose_button1 = sg.FilesBrowse('Choose')

label2 = sg.Text('Select destination folder')
input2 = sg.Input(key=DESTINATION_KEY, enable_events=True)
choose_button2 = sg.FolderBrowse('Destination')

compress_button = sg.Button("Compress Button", key=SUBMIT_BUTTON, disabled=True)
output_label = sg.Text('', key=OUTPUT_KEY)

layout_holder = [
    [label1, input1, choose_button1],
    [label2, input2, choose_button2],
    [compress_button, output_label]
]

window = sg.Window('File Compressor', layout_holder)

while True:
    event, values = window.read()

    if event in (sg.WIN_CLOSED, None):
        break

    paths = values[CHOSE_KEY].split(';') if values[CHOSE_KEY] else []
    destination_folder = values[DESTINATION_KEY]

    enabled = bool(paths) and bool(destination_folder)
    window[SUBMIT_BUTTON].update(disabled=False)

    if event == SUBMIT_BUTTON and enabled:
        try:
            make_archive(paths, destination_folder)
            window[OUTPUT_KEY].update(value='Files were compressed successfully!')
        except Exception as e:
            print(e)
            window[OUTPUT_KEY].update(value='Something went wrong, please try again')

window.close()