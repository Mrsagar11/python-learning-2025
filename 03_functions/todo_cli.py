tasks = []

def add_task(task):
    tasks.append({"task": task, "done": False})
    print(f"Added task: {task}")

def show_tasks():
    print("\nYour Tasks:")
    for idx, item in enumerate(tasks, 1):
        status = "[x]" if item["done"] else "[ ]"
        print(f"{idx}. {status} {item['task']}")

def mark_done(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print(f"Task {index+1} marked complete.")

if __name__ == "__main__":
    add_task("Learn Python lists")
    add_task("Write CLI script")
    mark_done(0)
    show_tasks()
