import json
from rich.console import Console
from rich.table import Table

console = Console()
tasks = []


def save_tasks():
  with open("tasks.json", "w") as file:
    json.dump(tasks, file)

def load_tasks():
  with open("tasks.json", "r") as file:
    return json.load(file)

def add_task():
  title = input("Task title:\n")
  task = {
    "title": title,
    "completed": False
  }
  tasks.append(task)
  save_tasks()
  console.print("Task added.")

def view_task():
  table = Table(title="Task Tracker", title_style="bold cyan")
  table.add_column("Number", style="white")
  table.add_column("Title", style="cyan")
  table.add_column("Completed", style="green")

  for index, task in enumerate(tasks):
    if task["completed"]:
      completed_text = "[green]Yes[/green]"
    else:
      completed_text = "[red]Yes[/red]"
    table.add_row(
        str(index +1),
        task["title"],
        completed_text
          )
    console.print(table)

def show_menu():
  print()
  print("Stunning Tasks!")
  print("1. View tasks")
  print("2. Add task")
  print("3. Exit")

tasks = load_tasks()

while True:
  show_menu()
  choice = input("Choose an option: ")
  if choice == "1":
    for i in range(100):
      print()
    view_task()
  elif choice == "2":
    add_task()
  elif choice == "3":
    print("Goodbye.")
    break
  else:
    print("Invalid option.")
