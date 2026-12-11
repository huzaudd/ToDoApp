import streamlit as st
from modules import functions, constants

# 1. Inițializare corectă a stării
if "todos" not in st.session_state:
    st.session_state.todos = functions.get_todos()

# 2. Funcția de adăugare
def add_todo():
    new_todo = st.session_state.get(constants.TO_DO_INPUT_KEY, "").strip()
    if new_todo:
        st.session_state.todos.append(new_todo + "\n")
        functions.write_todos(st.session_state.todos)
        st.session_state[constants.TO_DO_INPUT_KEY] = ""

st.title("My Todo App")
st.subheader("This is my todo app")
st.write("This app is to increase my productivity")

# 3. Afișare + ștergere (colectează, apoi șterge)
to_delete = []
for index, todo in enumerate(st.session_state.todos):
    # checkbox-ul primește o cheie stabilă, nu un index care se schimbă
    checkbox = st.checkbox(todo.strip(), key=f"todo_{todo}")
    if checkbox:
        to_delete.append(todo)

if to_delete:
    for item in to_delete:
        st.session_state.todos.remove(item)
    functions.write_todos(st.session_state.todos)
    st.rerun()

# 4. Input & Buton
st.text_input(
    "Add new todo",
    placeholder="Write here the to do",
    key=constants.TO_DO_INPUT_KEY,
)

st.button("Add", key=constants.ADD_CASE, on_click=add_todo)