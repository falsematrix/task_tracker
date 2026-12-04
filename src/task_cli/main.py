from pathlib import Path
import argparse


def main():
    parser = argparse.ArgumentParser(description="nothing yet")
    parser.add_argument("command")
    args = parser.parse_args()
    print(args.command)

    file_path = Path(__file__).parent / "tasks.json"
    open(file_path, "w")