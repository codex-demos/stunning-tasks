from storage import  load_tasks
from helpers import view_task, add_task, show_menu
tasks = []

tasks = load_tasks()

while True:
  show_menu()
  choice = input("Choose an option: ")
  if choice == "1":
    for i in range(100):
      print()
    view_task(tasks)
  elif choice == "2":
    add_task(tasks)
  elif choice == "3":
    print("Goodbye.")
    break
  else:
    print("Invalid option.")
