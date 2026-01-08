from storage import load_contacts
from operations import (
    add_contact,
    search_contact,
    update_contact,
    delete_contact,
    list_contacts,
    export_to_csv
)


def display_menu():
    print("\n--- Phonebook Application ---")
    print("1. Add Contact")
    print("2. Search Contact (Partial)")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. List All Contacts")
    print("6. Export to CSV")
    print("7. Exit")


def main():
    phonebook = load_contacts()

    while True:
        display_menu()
        choice = input("Choose (1-7): ").strip()

        if choice == "1":
            add_contact(phonebook)
        elif choice == "2":
            search_contact(phonebook)
        elif choice == "3":
            update_contact(phonebook)
        elif choice == "4":
            delete_contact(phonebook)
        elif choice == "5":
            list_contacts(phonebook)
        elif choice == "6":
            export_to_csv(phonebook)
        elif choice == "7":
            print("Exiting application.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
