import json
def save_tasks(tasks):
  with open("tasks.json", "w") as file:
    json.dump(tasks, file)

def load_tasks():
  with open("tasks.json", "r") as file:
    return json.load(file)