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
    def list_task():
        for index, task in enumerate(total_added_task, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{index}. {task["task"]} - {status}")
            
    user_input = input("Which task do you want to perform\n")

    # Create a new task
    if user_input == "1":
        while True:
            try:
                num_of_task = int(input("How many tasks to you want to add\n"))

                if num_of_task <= 0:
                    print("Enter a valid number")
                    continue

                break

            except ValueError:
                print("Invalid user input")
                continue

        for task in range(num_of_task):
            added_task = input("Add a task\n")
            total_added_task.append({
                "task": added_task,
                "completed": False
            })
        print("Tasks added successfully")

    # View available tasks
    elif user_input == "2":
        if total_added_task == []:
            print("There are no available tasks")
        else:
            for index, task in enumerate(total_added_task, start=1):
                status = "Completed" if task["completed"] else "Pending"
                print(f"{index}. {task["task"]} - {status}")

    # Edit a task
    elif user_input == "3":
        if total_added_task == []:
            print("There are no available tasks to edit")
        else:
            while True:
                try:
                    task_number = int(input("Which task do you want edit\n"))
                    if task_number <= 0 or task_number > len(total_added_task):
                        print("Invalid input, enter a task number amongst the available tasks")
                    else:
                        new_task = input("Enter a new task\n")
                        total_added_task[task_number - 1]["task"] = new_task
                        list_task()
                        print("Your task has been edited sucessfully")
                except ValueError:
                    print("Enter valid number to edit")
                break

    # Add a task to the available tasks
    elif user_input == "4":
        add_to_current = input("What task do you want to add\n")
        total_added_task.append({
            "task": add_to_current,
            "completed": False
        })
        list_task()
        print("Your task has been added sucessfully")

    # Remove a task
    elif user_input == "5":
        if total_added_task == []:
            print("There are no available tasks to remove")
        else:
            while True:
                remove_task_question = int(input("Which task do you want to remove\n"))
                
                if remove_task_question <= 0 or remove_task_question > len(total_added_task) :
                    print("This task is not part of the available task")
                else:
                    total_added_task.pop(remove_task_question - 1)
                    print("Task removed successfully")
                    list_task()
                    break

    # Mark task as complete
    elif user_input == "6":
        if total_added_task == []:
            print("There are no available tasks to mark as complete")
        else:
            complete_task_question = int(input("Which task have you completed\n"))
            total_added_task[ complete_task_question - 1]["completed"] = True
            print(f"{total_added_task[ complete_task_question - 1]["task"]} has been completed")

    # Exit the app
    elif user_input == "7":
        print("Thank you for using my To-do list app. See you next time!!!")
        exit()

    else:
        print("Invalid choice, please choose between 1 to 7")
