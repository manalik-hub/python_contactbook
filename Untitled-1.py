def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    with open("contacts.txt", "a") as f:
        f.write(f"{name},{phone},{email}\n")

def view_contacts():
    try:
        with open("contacts.txt", "r") as f:
            lines = f.readlines()
            for line in lines:
                name, phone, email = line.strip().split(",")
                print(f"Name: {name}, Phone: {phone}, Email: {email}")
    except FileNotFoundError:
        print("No contacts found.")

def search_contact():
    search = input("Enter name to search: ")
    found = False
    try:
        with open("contacts.txt", "r") as f:
            lines = f.readlines()
            for line in lines:
                name, phone, email = line.strip().split(",")
                if search.lower() in name.lower():
                    print(f"Name: {name}, Phone: {phone}, Email: {email}")
                    found = True
        if not found:
            print("Contact not found.")
    except FileNotFoundError:
        print("No contacts found.")

def main():
    while True:
        print("\n1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
