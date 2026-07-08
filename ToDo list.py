todo_list = []

while True:
    
    if not todo_list:
        print("Список пуст.")
    else:
        index = 1
        for tasks in todo_list:
            print(f"{index}. {tasks}")
            index += 1    

    print("options:")
    print("1) Adding task")
    print("2) Remove task")
    print("3) Quit")

    choice = input()

    if choice == "1":
        print("Adding task")
        new_task = input("Enter the Task: ")
        todo_list.append(new_task)        
        print(f"Added {new_task}")
    elif choice == "2":
        if not todo_list:
            print("Your Todo list is empty")
        else:
            todo_list.pop()
    elif choice == "3":
        print("Quiting")
        break            