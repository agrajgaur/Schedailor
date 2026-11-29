# Problem Identification: People not being able to create an optimised schedule that is suitable for them and provides maximum efficiency and comfortability. 

# Objective: # Schedailor allows the user especially university students to optimise their existing or non existing schedule into a new efficient schedule tailor made for anyone
            # who makes use of this program!
# Initial Planning for python implementation 

    # Asking subjective inputs: 

        # What we can fetch from user related to his schedule, what he does in a day?

        # Is he a day scholar or hosteller?

        # When does he wake up?
            # Is it consistent?
            # or if not then the schedule should be made according to when he wakes up

        # How,what and how many activities he performs in a day?

        # What's his organisation's schedule (Work or Classes duration)?

        # Unpredictable changes in organisation's schedule.

        # Extra time spend for events organised by organisation depending on its priority to attend.

        # How much time does he spends in breakfast,lunch,dinner or possibly any other time when he's eating ?

        # How long and how frequent breaks he takes while doing work?

        # When does he usually sleeps?

# Scope : Mainly college students along with corporate sector

# Proposed Solution and Approach:

    # Converting subjective inputs into a schedule.

# Priority Levels and Toughness of task criteria Implementation

# When does he prefer to study and assigning tasks of low priority level at other time of the day.

# Toughness of task criteria asks an input of whether user prefers to move from easy to difficult task or vice versa or performing task of a favourite subject is preferred more or the least one

# Priority levels of deadlines

# --------------------------------------------------------------------------------------------------------------------------------- #

# Ag: Initialised before , added condition for making sure the inputted format matches the asked format

# list_tasks = []

# while True :
#     store_tasks = input('Task : Duration(in hrs) to complete the task : Toughness level of the task(1-10) : Priority level of the task(1-10) ')
#     split_tasks = store_tasks.split(':')

#     if store_tasks=='end':
#         break
    
#     if len(split_tasks) != 4:                                   # dtp should be in integer 
#         print("Error: Invalid input format. Please write in required format(e.g., Study:2:8:10)")
#         continue                   # Skips code below it for invalid input , and restarts the loop

#     list_tasks.append(split_tasks)

# --------------------------------------------------------------------------------------------------------------------------------- #

    # Ag : Formatting ; Ag,Sh,Pr : Brainstorming

        # To - do's - 1 (Storing,Filtering,Retrieval):

            # Sh : Assigning values to dictionaries and sorting tasks according to priority level {Tasks : [D,T,P]}

            # Pr : Confining inputs by using conditions and printing invalid input if invalid request recieved

            # Ag : Providing user with values associated with the respective tasks at the end of the loop and when asked 
                # along with returning the values(D:T:P) of inputted task by the user

            # To implement after above tasks are completed:

                # Strikethrough font on completed tasks when asked by the user to display status of tasks

# --------------------------------------------------------------------------------------------------------------------------------- #

#Sh ; ( Ag : Polished ):

# sorted_tasks=[]
# while list_tasks:
#     first_task = list_tasks[0]
#     for task in list_tasks:
#         if int(task[3])>int(first_task[3]):         # Priority of task at index 3 of each task nested list
#             first_task=task
#     sorted_tasks.append(first_task)
#     list_tasks.remove(first_task)

# new_tasks_dict = {}

# for task_as_key in sorted_tasks:
#     new_tasks_dict[task_as_key[0]]=task_as_key[1:]

# print(new_tasks_dict)

# --------------------------------------------------------------------------------------------------------------------------------- #

# Ag: 

# while True:
#     y_n = input('Do you want to retrieve inputted information associated with a task inputted earlier ? (Yes/No) ')
#     if y_n.lower() == 'yes':
#         retrieval_of_task = input('Enter the task ')
#         if retrieval_of_task in new_tasks_dict:
#             print(new_tasks_dict[retrieval_of_task])
#     else:
#         break

# --------------------------------------------------------------------------------------------------------------------------------- #

    # Ag : Formatting ; Ag,Sh,Pr,Bh : Brainstorming

        # To - do's - 2 (Polishing Output,Completion and Deleltion of tasks):

            # Sh : Polishing of output -> Current output    --> {'eating': ['5', '3', '8'], 'sleeping': ['7', '1', '3']}

            #                        Output to achieve --> 1. ☑ 'eating'   --> [' 5 hours ',' Toughness - 3 ',' Priority - 8 '] 
            #                                              2. ◻ 'sleeping' --> [' 7 hours ',' Toughness - 1 ',' Priority - 3 '] 

            # Implementation of completion of a task -->

                # Ag: Transferring the tasks that are completed into a diffrent dictionary consisting of completed tasks(being done on a daily or weekly task)
                #     along with having same format to be achieved whilst polishing the orignial one.

                # Conditions required to delete a task forever directly or delete the tasks from the completed tasks dictionary

                # A bigger while loop encapsuling the other smaller while loop code blocks inside of which a input would be asked,
                # for the user whether if he wants to add task,delete tasks forever,check out completed tasks or retrieve tasks

                # Pr : A non - interactive checkbox showing whether if a task is completed beside the task
                #      and a task number for the convienience of marking a task as complete or incomplete by the user's input as the task number itself
                #      when asked using another while loop

            # Showing the top 5 tasks according to priority level, and if inputted to see the remaining tasks , print the next 5
            # or if inputted to show all of them, print all of the tasks.


        # After logic & backend completion, moving on to UI implementation connected to python

# --------------------------------------------------------------------------------------------------------------------------------- #


    # Ag : Brainstorming ; Ai : Formatting

        # To - do's - 3 (Implementation of file handling due to working of current loops whilst requiring a bigger while loop) -->

            # Saving state (Write): Exporting the active tasks and completed tasks dictionaries into a .txt or .csv file before the program exits so data isn't lost.

            # Loading state (Read): Fetching and parsing the saved file when the program launches to rebuild the dictionaries, allowing the user to pick up where they left off.

            # Auto-update mechanism: Overwriting or appending to the save file dynamically whenever a user adds, completes, or deletes a task in the main menu loop.
            
# --------------------------------------------------------------------------------------------------------------------------------- #


# Pr : added a main menu which infinitely runs unless the user opts out using ctrl c / inputting q (quit)
   #   : implemented choices for adding a task, and quitting the program. (editing tasks will be implemented later)
   #   : added a display for the inputted tasks

# --------------------------------------------------------------------------------------------------------------------------------- #

# Ag: Extensively polished codeblock of Pr along with implementation of os library and few small features including color formatting 
#     for a much cleaner ui of the program

import os
import subprocess

tasks = []
choice_counter = 0

# --- FILE HANDLING: Load saved tasks on startup ---
if os.path.exists("tasks.txt"):
    with open("tasks.txt", "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) == 5:
                tasks.append([parts[0], int(parts[1]), int(parts[2]), int(parts[3]), parts[4] == "True"])

def save_tasks():
    with open("tasks.txt", "w") as f:
        for t in tasks:
            f.write(f"{t[0]}|{t[1]}|{t[2]}|{t[3]}|{t[4]}\n")

# Colour Palette
CYAN_HEADING = "\033[1;4;7;36m"
CYAN_BOLD = "\033[1;36m"
RED_BOLD = "\033[1;31m"
GREEN_BOLD = "\033[1;32m"
YELLOW_BOLD = "\033[1;33m"
BLUE_BOLD = "\033[1;34m"
MAGENTA_BOLD = "\033[1;35m"
WHITE_BOLD = "\033[1;37m"
RESET = "\033[0m"

while True:
    subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)

    print('\n\n')
    print(f"\033[1;36m+{'=' * 100}+\033[0m")
    print(f"  {CYAN_HEADING}                                             SCHEDAILOR                                           {RESET}")
    print(f"\033[1;36m+{'=' * 100}+\033[0m")
    print(f'{MAGENTA_BOLD}                        - Your scheduler, tailored specially for your own needs{RESET}')
    print(f"          \n{CYAN_BOLD}[V]{RESET}iew Schedule   {CYAN_BOLD}[A]{RESET}dd Tasks    {CYAN_BOLD}[E]{RESET}dit / Complete Tasks    {CYAN_BOLD}[Q]{RESET}uit \n")

    if choice_counter == 0:
        choice = input("\nWhere would you like to begin with ? ").lower().strip()
    else:
        choice = input("\nAny other requests :) ? ").lower().strip()

    # -------------------- QUIT --------------------
    if choice == "q":
        save_tasks()
        choice_counter = 0
        print(f"\n{GREEN_BOLD}Tasks saved! {MAGENTA_BOLD}Closing Schedailor. Goodbye!{RESET}\n")
        break

    # -------------------- VIEW SCHEDULE (WITH SORTING) --------------------
    elif choice == 'v':
        choice_counter += 1
        if not tasks:
            print(f"{YELLOW_BOLD}No Tasks Yet!{RESET} ")
            input("\nPress Enter to return to the Main Menu...")
        else:
            print(f"\n{YELLOW_BOLD}Sort Schedule By:{RESET} [1] Priority (High-Low) | [2] Toughness (High-Low) | [3] Duration (Low-High) | [Enter] Default")
            sort_choice = input("Choice: ").strip()

            if sort_choice == '1':
                tasks.sort(key=lambda x: x[3], reverse=True)
            elif sort_choice == '2':
                tasks.sort(key=lambda x: x[2], reverse=True)
            elif sort_choice == '3':
                tasks.sort(key=lambda x: x[1])

            for i, task in enumerate(tasks, 1):
                check = f'{GREEN_BOLD} ☑ {RESET}' if task[4] else f'{RED_BOLD} ◻ {RESET}'
                print(f"\n {WHITE_BOLD}{i}.{RESET} {check} {WHITE_BOLD}{task[0].title()}{RESET}")
                print(f"    Duration : {BLUE_BOLD}{task[1]}{RESET} hours {CYAN_BOLD}|{RESET} Toughness : {BLUE_BOLD}{task[2]}{RESET}/10 {CYAN_BOLD}|{RESET} Priority : {BLUE_BOLD}{task[3]}{RESET}/10")

            input("\nPress Enter to return to the Main Menu...")

    # -------------------- ADD TASKS --------------------
    elif choice == "a":
        choice_counter += 1
        print(f"\n{YELLOW_BOLD}Please Type In Your Task Within The Given Format{RESET} ")
        while True:
            store_tasks = input(f'Task Name : Duration(hrs) : Toughness(1-10) : Priority(1-10)  {YELLOW_BOLD}(Enter "end" to stop){RESET}\n')

            if store_tasks.strip().lower() == 'end':
                save_tasks()
                print(f'\n{YELLOW_BOLD}View your tasks by entering V in the main menu!{RESET}')
                input("Press Enter to return to the Main Menu... ")
                break

            split_tasks = store_tasks.split(':')

            if len(split_tasks) != 4:
                print(f'\n{RED_BOLD}Invalid input format. Please use format (e.g., Study:2:8:10){RESET}')
                continue

            for i in range(len(split_tasks)):
                split_tasks[i] = split_tasks[i].strip()

            is_valid = True
            for i in range(1, len(split_tasks)):
                try:
                    split_tasks[i] = int(split_tasks[i])
                except ValueError:
                    print(f'\n{RED_BOLD}Please use valid whole numbers for Duration, Toughness, and Priority.{RESET}')
                    is_valid = False
                    break

                if i == 1 and split_tasks[i] <= 0:
                    print(f"{RED_BOLD}Duration must be greater than 0.{RESET}")
                    is_valid = False
                    break
                elif i > 1 and not (1 <= split_tasks[i] <= 10):
                    print(f"{RED_BOLD}Toughness and Priority must be between 1 and 10.{RESET}")
                    is_valid = False
                    break

            if not is_valid:
                continue

            split_tasks.append(False)  # Default checkbox state = Incomplete
            tasks.append(split_tasks)
            save_tasks()
            print(f'{GREEN_BOLD}Task "{split_tasks[0]}" Added Successfully!{RESET}\n')

    # -------------------- EDIT / CHECKBOX / DELETE --------------------
    elif choice == 'e':
        choice_counter += 1
        if not tasks:
            print(f"\n{YELLOW_BOLD}No Tasks Available to Edit!{RESET}")
            input("\nPress Enter to return to the Main Menu...")
            continue

        while True:
            print(f"\n{CYAN_BOLD}--- YOUR TASKS ---{RESET}")
            for i, task in enumerate(tasks, 1):
                check = f'{GREEN_BOLD} ☑ {RESET}' if task[4] else f'{RED_BOLD} ◻ {RESET}'
                print(f" {WHITE_BOLD}{i}.{RESET} {check} {task[0].title()} (Dur: {task[1]}h | Tough: {task[2]}/10 | Prio: {task[3]}/10)")

            pick = input(f"\nEnter Task Number to Edit/Complete {YELLOW_BOLD}(or '0' to go back){RESET}: ").strip()
            if pick == '0':
                break

            try:
                idx = int(pick) - 1
                if not (0 <= idx < len(tasks)):
                    print(f"{RED_BOLD}Invalid task number!{RESET}")
                    continue
            except ValueError:
                print(f"{RED_BOLD}Please enter a valid number!{RESET}")
                continue

            selected = tasks[idx]
            print(f"\nSelected: {WHITE_BOLD}{selected[0].title()}{RESET}")
            print(f"{CYAN_BOLD}[1]{RESET} Toggle Complete / Incomplete (☑ / ◻)")
            print(f"{CYAN_BOLD}[2]{RESET} Edit Task Details")
            print(f"{CYAN_BOLD}[3]{RESET} Delete Task Forever")
            print(f"{CYAN_BOLD}[4]{RESET} Cancel")

            action = input("Choose an action: ").strip()

            # 1. Checkbox Toggle
            if action == '1':
                selected[4] = not selected[4]  # Flips True -> False or False -> True
                status = f"{GREEN_BOLD}Completed ☑{RESET}" if selected[4] else f"{RED_BOLD}Incomplete ◻{RESET}"
                save_tasks()
                print(f'Task "{selected[0]}" marked as {status}!\n')

            # 2. Edit Details
            elif action == '2':
                print(f"{YELLOW_BOLD}(Press Enter without typing to keep the current value){RESET}")
                new_name = input(f"New Name [{selected[0]}]: ").strip()
                if new_name:
                    selected[0] = new_name

                new_dur = input(f"New Duration [{selected[1]}]: ").strip()
                if new_dur.isdigit() and int(new_dur) > 0:
                    selected[1] = int(new_dur)

                new_tough = input(f"New Toughness 1-10 [{selected[2]}]: ").strip()
                if new_tough.isdigit() and 1 <= int(new_tough) <= 10:
                    selected[2] = int(new_tough)

                new_prio = input(f"New Priority 1-10 [{selected[3]}]: ").strip()
                if new_prio.isdigit() and 1 <= int(new_prio) <= 10:
                    selected[3] = int(new_prio)

                save_tasks()
                print(f"{GREEN_BOLD}Task updated successfully!{RESET}\n")

            # 3. Delete Task
            elif action == '3':
                removed = tasks.pop(idx)
                save_tasks()
                print(f'{RED_BOLD}Task "{removed[0]}" deleted permanently!{RESET}\n')
                if not tasks:
                    input("All tasks cleared. Press Enter to return to Main Menu...")
                    break

            elif action == '4':
                continue
            else:
                print(f"{RED_BOLD}Invalid action!{RESET}")

    # -------------------- INVALID MENU OPTION --------------------
    else:
        print(f'\n{RED_BOLD}Invalid input! Please select [V], [A], [E], or [Q].{RESET}')
        input("\nPress Enter to return to the Main Menu...")

# --------------------------------------------------------------------------------------------------------------------------------- #

# To - do's 4

    # Sh: Storing the added  schedules into one time , daily , weekly or monthly category 
    #     and displaying the required category when prompted by the user inside view schedule input.

    # Pr: Sorting the tasks of a schedule acc to either duration,toughness,priority or mix of them suitably
    #     and marking task as incomplete or complete using the checkbox system.

    # Ag: Edit Tasks option implementation 

# --------------------------------------------------------------------------------------------------------------------------------- #
