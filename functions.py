def get_todos(filepath):
    """Read and store the file, then return it has a list """
    with open(filepath, "r") as raw_file:
        raw_todos = raw_file.readlines()
    return raw_todos

def write_todos(filepath, datas):
    """Write and Update the file"""
    with open(filepath, "w") as local_file:
        local_file.writelines(datas)

if __name__ == "__main__":
    print("hi")