import json
import os

FILE_NAME = "phonebook.json"


def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


def save_contacts(phonebook):
    with open(FILE_NAME, "w") as file:
        json.dump(phonebook, file, indent=4)
