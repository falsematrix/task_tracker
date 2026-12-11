import json
import argparse
from pathlib import Path
from datetime import datetime 


FILE_PATH = Path(__file__).parent / "tasks.json"

def wjson(tasks):
    with open(FILE_PATH, "w") as f:
        json.dump(tasks, f)

def rjson():
    with open(FILE_PATH, "r") as f:
        return json.load(f)
    

def main():
    parser = argparse.ArgumentParser(description="nothing yet")
    parser.add_argument("command", choices=["add", "delete", "list"])#, "update", "list", "list-done", "list-todo", "list-in-progress", "mark-done", "mark-in-progress"])
    parser.add_argument("task", nargs="*")
    args = parser.parse_args()

    if not FILE_PATH.exists(): 
        wjson({})
   
    tasks = rjson()

    if args.command == "add":
        id = max(map(int, tasks.keys()), default=0) + 1

        tasks[str(id)] = {
            "description": " ".join(args.task),
            "status": "todo", 
            "createdAt": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        wjson(tasks)
        print(f"Task added successfully (ID: {id})")

    elif args.command == "list":
        if tasks:
            [print(t) for t in tasks.items()]
        else:
            print("No task to track")

    elif args.command == "delete":
        ids = list(map(int, tasks.keys()))
        if int(args.task[0]) in ids: del tasks[(args.task[0])]
        wjson(tasks)





   