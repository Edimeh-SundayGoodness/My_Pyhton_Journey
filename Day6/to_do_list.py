print("WELCOME TO MY TO-DO LIST APP")

print("Hello User, Enter an action:")

print("1. Create a task")
print("2. View available tasks")
print("3. Edit a task")
print("4. Add a task to the current task")
print("5. Delete a task")
print("6. Mark task as complete")
print("7. Exit the app")

total_added_task = []
while True:
    user_input = input("Which task do you want to perform\n")
    
    if user_input == "1":
        try:
            num_of_task = int(input("How many tasks to you want to add\n"))
            if num_of_task != int(num_of_task):
                print("Enter a valid number")
        except ValueError:
            print("Invalid user input")

        for task in range(num_of_task):
            added_task = input("Add a task\n")
            total_added_task.append(added_task)
        print("Tasks added successfully")

    elif user_input == "2":
        if total_added_task == []:
            print("There are no available tasks")
        else:
            print("Your available tasks are:")
            print(total_added_task)

    elif user_input == "3":
        if total_added_task == []:
            print("There are no available tasks to remove")
        else:
            task_number = int(input("Which task do you want edit\n"))
            new_task = input("Enter a new task\n")
            total_added_task[task_number - 1] = new_task
            print(total_added_task)

    elif user_input == "4":
        add_to_current = input("What task do you want to add\n")
        total_added_task.append(add_to_current)
        print(total_added_task)

    elif user_input == "5":
        if total_added_task == []:
            print("There are no available tasks to remove")
        else:
            remove_task_question = int(input("Which task do you want to remove\n"))
            total_added_task[ remove_task_question - 1] = remove_task_question
            removed_task = total_added_task.remove(remove_task_question)
            print(total_added_task)

    elif user_input == "7":
        print("Thank you for using my To-do list app. See you next time")
        exit()

