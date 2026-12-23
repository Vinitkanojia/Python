#  TO-DO List CLI

file_name="Tasks.txt"

def load_tasks():
    with open(file_name,"r") as f:
        tasks=f.readlines
        return tasks

def save_tasks(tasks):
    with open(file_name,"w") as f:
        for task in tasks:
            f.write(task)

def show_tasks(tasks):
    if not tasks:
        print("No tasks to show.")
    for i,task in enumerate(tasks):
        print(f"{i+1}. {task.strip()}")

def task_index(tasks):
    show_tasks(tasks)
    choice = input("Enter task number: ")
    if choice.isdecimal() and 1 <= int(choice) <= len(tasks):
        return int(choice) - 1
    print("Invalid task number.")
    return None

       

def main():
    tasks=load_tasks()

    while True:
        print("\n----- To-Do List CLI ----")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark  Done")
        print("5. Delete Task")
        print("4. Exit")
        choice=input("Enter your choice: ")
        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                tasks.append("[ ] " + task)
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Task cannot be empty.")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            index = task_index(tasks)
            if index is not None:
                tasks[index] = "[x]" + tasks[index][3:]
                save_tasks(tasks)
                print("Task marked as done.")
        elif choice == "4":
            index = task_index(tasks)
            if index is not None:
                tasks.pop(index)
                save_tasks(tasks)
                print("Task deleted.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

main()            
   


#  Quiz Game

q= [
    ("Which keyword defines a function in Python?",
     ["func", "def", "function", "define"], "b"),
    ("Which data type is immutable?",
     ["list", "dict", "tuple", "set"], "c"),
    ("What is the output of 7 // 2?",
     ["3.5", "4", "1", "3"], "d"),
    ("Which symbol starts a comment in Python?",
     ["#", "//", "--", "/*"], "a"),
    ("Which function gives the length of a list?",
     ["size()", "len()", "count()", "length()"], "b"),
]

def main():
    score = 0
    letters = ["a", "b", "c", "d"]

    for number, (question, options, answer) in enumerate(q, start=1):
        print(f"\nQ{number}. {question}")
        for letter, option in zip(letters, options):
            print(f"  {letter}) {option}")

        choice = input("Your answer (a/b/c/d): ").strip().lower()
        while choice not in letters:
            choice = input("Please enter a, b, c or d: ").strip().lower()

        if choice == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer is {answer}.")

    print(f"\nYour score: {score}/{len(q)}")


main()