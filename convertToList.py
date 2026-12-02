import sys

def convert_to_list(file_path):
    with open(file_path, "r") as file:
        numbers = [int(line.strip()) for line in file]
    return numbers
