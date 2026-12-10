from modules.constants import FILE_PATH

def get_todos(filepath=FILE_PATH):
    """ Read a text file and return file of to-do items """
    with open(filepath) as file_local:
        return file_local.readlines()


def write_todos(new_todos_holder, filepath=FILE_PATH ):
    """  Write the to-do items list in the text file """
    with open(filepath,"w") as file_local:
        file_local.writelines(new_todos_holder)

