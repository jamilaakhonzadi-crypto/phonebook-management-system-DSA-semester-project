
class Contact:
    def __init__(self, name, phone_number):   # ✅ __init__ double underscore
        self.name = name
        self.phone_number = phone_number


class Phonebook:
    def __init__(self):                       # ✅ double underscore fixed
        self.contacts = []

    def add_contact(self, name, phone_number):
        new_contact = Contact(name, phone_number)
        self.contacts.append(new_contact)
        print(f"Contact '{name}' added successfully!")

    def view_contacts(self):
        if not self.contacts:
            print("No contacts available.")
        else:
            print("\nContacts List:")
            for i, contact in enumerate(self.contacts, start=1):
                print(f"{i}. Name: {contact.name}, Phone Number: {contact.phone_number}")

    def search_contact(self, name):
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                print(f"Name: {contact.name}, Phone Number: {contact.phone_number}")
                return
        print("Contact not found.")

    def delete_contact(self, name):
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                self.contacts.remove(contact)
                print(f"Contact '{name}' deleted successfully!")
                return
        print("Contact not found.")


def main():
    phonebook = Phonebook()

    while True:
        print("\nPhonebook Menu:")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone_number = input("Enter phone number: ")
            phonebook.add_contact(name, phone_number)
        elif choice == "2":
            phonebook.view_contacts()
        elif choice == "3":
            name = input("Enter name to search: ")
            phonebook.search_contact(name)
        elif choice == "4":
            name = input("Enter name to delete: ")
            phonebook.delete_contact(name)
        elif choice == "5":
            print("Exiting Phonebook... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":   # ✅ correct entry point
    main()
