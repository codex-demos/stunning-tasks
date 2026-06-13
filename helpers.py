from rich.table import Table
from storage import save_tasks
from rich.console import Console

console = Console()

def add_task(tasks):
  title = input("Task title:\n")
  task = {
    "title": title,
    "completed": False
  }
  tasks.append(task)
  save_tasks(tasks)
  console.print("Task added.")

def view_task(tasks):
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