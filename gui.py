import FreeSimpleGUI as sg
import functions

label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter todo")
add_button = sg.Button("Add")

app = sg.Window("My Todo App", layout=[[label], [input_box, add_button]])
app.read()
app.close()