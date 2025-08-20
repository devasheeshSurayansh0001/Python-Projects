def task():
    tasks = []  # empty list
    print("------ Welcome to the Task Lister App ------")

    # Safe input for initial tasks
    while True:
        try:
            total_task = int(input("Enter how many task(s) you want to enter : "))
            break
        except ValueError:
            print("Please enter a valid number.")

    for i in range(1, total_task + 1):
        while True:  # keep asking until a valid (non-duplicate OR user skips) input
            t = input(f"Enter the task {i} : ")
            if any(x.casefold() == t.casefold() for x in tasks):
                print(f"⚠️ Task '{t}' already exists.")
                choice = input("Do you want to enter another task instead? (yes/no): ").strip().lower()
                if choice in ("yes", "y"):
                    continue  # ask again for this same task number
                else:
                    print("Skipping this task entry...")
                    break  # move to next task number
            else:
                tasks.append(t)
                break  # task accepted → exit inner loop


    print("\nYour Current Tasks:")
    for i, t in enumerate(tasks, start=1):
        print(f"{i}. {t}")

    while True:
        try:
            operations = int(input(
                "\nChoose an operation:\n"
                "1 - Add Task\n"
                "2 - Update Task\n"
                "3 - Delete Task\n"
                "4 - View Tasks\n"
                "5 - Clear All Tasks\n"
                "6 - Exit/Stop\nEnter your choice here : "
            ))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if operations == 1:
            print("..................................... Adding A Task .....................................")
            print()
            add = input("Enter task you want to add : ")
            if any(x.casefold() == add.casefold() for x in tasks):
                print(f"Task '{add}' already exists!")
            else:
                tasks.append(add)
                print(f"Task '{add}' has been successfully added....")

        elif operations == 2:
            print("..................................... Updating A Task .....................................")
            print()
            update = input("Enter the task you want to update : ")
            update_cf = update.casefold()
            found = None
            for i, t in enumerate(tasks):
                if t.casefold() == update_cf:
                    found = i
                    break
            if found is not None:
                up_task = input("Enter the new task : ")
                tasks[found] = up_task
                print(f"Task '{update}' updated to '{up_task}'")
            else:
                print(f"'{update}' not found in the task list")

        elif operations == 3:
            print("..................................... Deleting A Task .....................................")
            print()
            del_val = input("Enter the task you want to delete : ")
            del_cf = del_val.casefold()
            found = None
            for i, t in enumerate(tasks):
                if t.casefold() == del_cf:
                    found = i
                    break
            if found is not None:
                removed = tasks.pop(found)
                print(f"Task '{removed}' has been deleted....")
            else:
                print(f"'{del_val}' not found in the task list")

        elif operations == 4:
            print("..................................... Displaying Tasks List .....................................")
            print()
            if tasks:
                print("\nYour Current Tasks:")
                for i, t in enumerate(tasks, start=1):
                    print(f"{i}. {t}")
            else:
                print("No tasks in your list.")

        elif operations == 5:
            print("..................................... Deleting All The Task .....................................")
            print()
            confirm = input("Are you sure you want to delete ALL tasks? (y/n): ").lower()
            if confirm in ('yes','y'):
                tasks.clear()
                print("All tasks cleared!")

        elif operations == 6:
            print("..................................... Exiting Task Lister App .....................................")
            confirm = input("Are you sure you want to exit? (y/n): ").lower()
            if confirm in ('yes','y'):
                print("....................................................................................................")
                print("                          🙏🙏🙏🙏 Thanks for Visiting 🙏🙏🙏🙏                  ")
                print("....................................................................................................")
                break

        else:
            print("No Service for entered number")

# Run the app
task()
