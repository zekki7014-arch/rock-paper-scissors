todo_list = []

while True:
    new_task = input("Enter the task:  ")
    todo_list.append(new_task)
    if not todo_list:
        print("Список пуст.")
    else:
        index = 1
        for tasks in todo_list:
            print(f"{index}. {tasks}")
            index += 1    