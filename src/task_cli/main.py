import argparse


def main():
    parser = argparse.ArgumentParser(description="nothing yet")
    parser.add_argument("command")
    args = parser.parse_args()
    print(args.command)
    print(args.command)