from functions import *
import time

#methods_of_functions = dir(list) | dir[{}]
#documentation_for_methods = help(list.method)

# print(help(enumerate))

# products = ['table', 'chair', 'door']
# for product, item in enumerate(products):
#     product = "Product"
#     print(f"{product}: {item}")

now = time.strftime("%b %d, %Y %H:%M:%S")
print("It is", now)

while True:
    user_action = input("Type add, show, edit, delete or exit: ")
    user_action = user_action.strip()
    # match user_action:
    #     case "add":
    #         todo = input("Enter a todo: ") + "\n"
    #         with open("files/todos.txt", "r") as file:
    #             todos = file.readlines()
    #         todos.append(todo)
    #         with open("files/todos.txt", "w") as file:
    #             file.writelines(todos)
    #     case "show":
    #         with open("files/todos.txt", "r") as file:
    #             todos = file.readlines()
    #         # new_todos = [item.strip("\n") for item in todos]
    #         for index, item in enumerate(todos):
    #             row = f"{index + 1}-{item.strip("\n")}"
    #             print(row)
    #     case "edit":
    #         number = int(input("Number of the todo to edit: "))
    #         with open("files/todos.txt", "r") as file:
    #             todos = file.readlines()
    #         number = number - 1
    #         new_todo = input("Enter new todo: ")
    #         todos[number] = new_todo + "\n"
    #         with open("files/todos.txt", "w") as file:
    #             file.writelines(todos)
    #     case "delete":
    #         number = int(input("Number of the todo to delete: "))
    #         with open("files/todos.txt", "r") as file:
    #             todos = file.readlines()
    #         todos.pop(number - 1)
    #         with open("files/todos.txt", "w") as file:
    #             file.writelines(todos)
    #         message = f"Todo number {number} has been deleted!"
    #         print(message)
    #     case "exit":
    #         break
    #     case _:
    #         print("You've entered and invalid data!\n"
    #               "Try Again!!")
    if user_action.startswith("add") or user_action.startswith("new"):
        todo = user_action[4:]
        todos = get_todos("files/todos.txt")
        todos.append(todo + "\n")
        write_todos("files/todos.txt", todos)
    elif user_action.startswith("show"):
        todos = get_todos("files/todos.txt")
        # new_todos = [item.strip("\n") for item in todos]
        for index, item in enumerate(todos):
            row = f"{index + 1}-{item.strip("\n")}"
            print(row)
    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            todos = get_todos("files/todos.txt")
            number = number - 1
            new_todo = input("Enter new todo: ")
            todos[number] = new_todo + "\n"
            write_todos("files/todos.txt", todos)
        except ValueError:
            print("Invalid Entry")
            continue
    elif user_action.startswith("delete"):
        try:
            number = int(user_action[9:])
            todos = get_todos("files/todos.txt")
            todos.pop(number - 1)
            write_todos("files/todos.txt", todos)
            message = f"Todo number {number} has been deleted!"
            print(message)
        except IndexError:
            print("YOU've entered an Invalid Entry!")
            continue
    elif user_action.startswith("exit"):
        break
    else:
        print("You've entered and invalid data!\n"
              "Try Again!!")