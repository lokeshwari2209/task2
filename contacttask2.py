contacts = []
while True:
    print("   CONTACT BOOK    ")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    choice = input("Enter Your Choice: ")
    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number:")
        email = input("Enter Email: ")
        address = input("Enter Address : ")
        contact = {
            "name": name,
            "phone":phone,
            "email":email,
            "address":address
            }
        contacts.append(contact)
        print("Contact Added Successfully")
    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts found")
        else:
            print("\nContact List:")
            for contact in contacts:
                print("Name:",contact["name"])
                print("phone:", contact["phone"])
    elif choice == "3":
        search = input("Enter name or phone number: ")
        found = False
        for contact in contacts:
            if contact["name"] == search or contact["phone"] == search:
                print("contact found")
                print("Name:",contact["name"])
                print("phone:", contact["phone"])
                print("Email:",contact["email"])
                print("address:", contact["address"])
                found = True
        if not found:
            print("contact not found")
    elif choice == "4":
        name = input("Enter contact Name to update:")
        found = False
        for contact in contacts:
            if contact["name"] == name:
                contact["phone"] = input("Enter new number:")
                contact["email"] = input("Enter new email:")
                contact["address"] = input("Enter new address:")
                print("contact updated successfully")
                found = True
            if not found:
                print("Contact not found")
    elif choice == "5":
        name = input("Enter contact Name:")
        found = False
        for contact in contacts:
            if contact["name"] == name:
                contacts.remove(contact)
                print("Contact removed successfully")
                found = True
                break
        if not found:
            print("contact not found:")
    elif choice == "6":
        print("Thank you for using Contact Book!:")
        break
    else:
        print("Invalid choice please try again")
                
                
            
                       
    
