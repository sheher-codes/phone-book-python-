import csv
from storage import save_contacts

CSV_FILE = "phonebook_export.csv"


def add_contact(phonebook):
    name = input("Enter name: ").strip().lower()
    if not name:
        print("Name cannot be empty.")
        return

    if name in phonebook:
        print("Contact already exists.")
        return

    number = input("Enter phone number: ").strip()
    if not number:
        print("Phone number cannot be empty.")
        return

    phonebook[name] = number
    save_contacts(phonebook)
    print("Contact added successfully.")


def search_contact(phonebook):
    keyword = input("Enter name or part of name: ").strip().lower()
    matches = {n: p for n, p in phonebook.items() if keyword in n}

    if not matches:
        print("No matching contacts found.")
        return

    print("\n--- Search Results ---")
    for name, number in matches.items():
        print(f"{name.title()} : {number}")


def update_contact(phonebook):
    name = input("Enter exact name to update: ").strip().lower()
    if name not in phonebook:
        print("Contact not found.")
        return

    new_number = input("Enter new phone number: ").strip()
    if not new_number:
        print("Phone number cannot be empty.")
        return

    phonebook[name] = new_number
    save_contacts(phonebook)
    print("Contact updated successfully.")


def delete_contact(phonebook):
    name = input("Enter exact name to delete: ").strip().lower()
    if name in phonebook:
        del phonebook[name]
        save_contacts(phonebook)
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


def list_contacts(phonebook):
    if not phonebook:
        print("Phonebook is empty.")
        return

    print("\n--- All Contacts ---")
    for name, number in phonebook.items():
        print(f"{name.title()} : {number}")


def export_to_csv(phonebook):
    if not phonebook:
        print("No contacts to export.")
        return

    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone Number"])

        for name, number in phonebook.items():
            writer.writerow([name.title(), number])

    print(f"Contacts exported to '{CSV_FILE}'.")
