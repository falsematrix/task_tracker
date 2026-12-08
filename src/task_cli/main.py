import json
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="nothing yet")
    parser.add_argument("command")
    args = parser.parse_args()
    print(args.command)

    file_path = Path(__file__).parent / "tasks.json"

    if not file_path.exists(): 
        with open(file_path, "w") as f:
            json.dump("tasks", f)

    with open(file_path, "r") as f:
        tasks = json.load(f)
    print(tasks)