tasks = []

def add_task(task):
    tasks.append(task)
    print("added:", task)

def view_tasks():
    if len(tasks) == 0:
        print("no tasks yet")
    else:
        for i, t in enumerate(tasks, start=1):
            print(i, "-", t)

def remove_task(n):
    if n > 0 and n <= len(tasks):
        print("removed:", tasks[n-1])
        tasks.pop(n-1)
    else:
        print("wrong number")

def main():
    while True:
        print("\n1 add  2 view  3 remove  4 quit")
        choice = input("your choice: ")

        if choice == "1":
            t = input("enter task: ")
            add_task(t)
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_tasks()
            try:
                n = int(input("task no: "))
                remove_task(n)
            except:
                print("enter a number")
        elif choice == "4":
            print("bye")
            break
        else:
            print("invalid")

main()
