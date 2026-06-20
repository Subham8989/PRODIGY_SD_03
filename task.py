import json
import os

FILENAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return {}

def save_contacts(contacts):
    with open(FILENAME, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact(contacts):
    print("\n--- Add New Contact ---")
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if name.lower() in (k.lower() for k in contacts):
        print(f"Contact '{name}' already exists.")
        return
    phone = input("Phone number: ").strip()
    email = input("Email address: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"✅ Contact '{name}' added successfully!")

def view_contacts(contacts):
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found.")
        return
    for i, (name, info) in enumerate(sorted(contacts.items()), 1):
        print(f"{i}. {name}")
        print(f"   📞 {info['phone']}")
        print(f"   ✉️  {info['email']}")
        print()

def search_contact(contacts):
    print("\n--- Search Contact ---")
    query = input("Enter name to search: ").strip().lower()
    results = {k: v for k, v in contacts.items() if query in k.lower()}
    if not results:
        print("No matching contacts found.")
    else:
        for name, info in results.items():
            print(f"\n  Name : {name}")
            print(f"  Phone: {info['phone']}")
            print(f"  Email: {info['email']}")

def edit_contact(contacts):
    print("\n--- Edit Contact ---")
    name = input("Enter the name of the contact to edit: ").strip()
    match = next((k for k in contacts if k.lower() == name.lower()), None)
    if not match:
        print(f"Contact '{name}' not found.")
        return
    print(f"Editing '{match}' (press Enter to keep current value)")
    new_name  = input(f"New name [{match}]: ").strip() or match
    new_phone = input(f"New phone [{contacts[match]['phone']}]: ").strip() or contacts[match]['phone']
    new_email = input(f"New email [{contacts[match]['email']}]: ").strip() or contacts[match]['email']

    if new_name != match:
        contacts[new_name] = contacts.pop(match)
        match = new_name
    contacts[match]['phone'] = new_phone
    contacts[match]['email'] = new_email
    save_contacts(contacts)
    print(f"✅ Contact updated successfully!")

def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    name = input("Enter the name of the contact to delete: ").strip()
    match = next((k for k in contacts if k.lower() == name.lower()), None)
    if not match:
        print(f"Contact '{name}' not found.")
        return
    confirm = input(f"Are you sure you want to delete '{match}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        del contacts[match]
        save_contacts(contacts)
        print(f"✅ Contact '{match}' deleted.")
    else:
        print("Deletion cancelled.")

def main():
    contacts = load_contacts()
    print("📒 Welcome to Contact Management System")

    menu = {
        "1": ("Add contact",    lambda: add_contact(contacts)),
        "2": ("View all",       lambda: view_contacts(contacts)),
        "3": ("Search contact", lambda: search_contact(contacts)),
        "4": ("Edit contact",   lambda: edit_contact(contacts)),
        "5": ("Delete contact", lambda: delete_contact(contacts)),
        "6": ("Exit",           None),
    }

    while True:
        print("\n" + "=" * 35)
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")
        print("=" * 35)
        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Goodbye! 👋")
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()