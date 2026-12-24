contacts = {}

def add_contact():
    phone = input("Enter phone number: ")
 
    if phone in contacts:
        print("Contact already exists!")
        return

    name = input("Enter name: ")
    email = input("Enter email: ")

    contacts[phone] = {"name": name, "email": email}
    print("Contact added successfully!")

def search_contact():
    search = input("Enter name or phone number: ").lower()
    found = False

    for phone, details in contacts.items():
        if search in details["name"].lower() or search in phone:
            print("\nName:", details["name"])
            print("Phone:", phone)
            print("Email:", details["email"])
            found = True

    if not found:
        print("Contact not found!")

def update_contact():
    phone = input("Enter phone number to update: ")

    if phone in contacts:
        name = input("Enter new name: ")
        email = input("Enter new email: ")

        contacts[phone]["name"] = name
        contacts[phone]["email"] = email

        print("Contact updated successfully!")
    else:
        print("Contact not found!")

def delete_contact():
    phone = input("Enter phone number to delete: ")

    if phone in contacts:
        del contacts[phone]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")

def view_contacts():
    if not contacts:
        print("No contacts available!")
        return

    for phone, details in contacts.items():
        print("\nName:", details["name"])
        print("Phone:", phone)
        print("Email:", details["email"])

def main():
    while True:
        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            view_contacts()
        elif choice == "6":
            print("Thank you for using the Contact Management System!")
            break
        else:
            print("Invalid choice! Please try again.")

main()