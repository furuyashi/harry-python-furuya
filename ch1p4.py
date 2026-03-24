# ch1 problem 4:Write a program to print the contents of a directory using the os module.
# search online for the function which does that
import os

def print_directory_contents(path):
    try:
        entries = os.listdir(path)  # returns list of names in the directory
    except FileNotFoundError:
        print(f"Error: Directory {path} not found.")
        return
    except PermissionError:
        print(f"Error: Permission denied for directory {path}.")
        return

    for name in entries:
        print(name)

if __name__ == "__main__":
    directory = input("Enter directory path: ")
    print_directory_contents(directory)
