amount = input("how many contacts would you like to add? ")

Contacts = []


for i in range(int(amount)):
    name = input("What's the name? ")

    phone = input("What's the phone number? ")

    email = input("What's the email address? ")

    contact = {"Name": name, "Phone": phone, "Email": email}
    Contacts.append(contact)

print("--Contacts--")
for contact in Contacts:
    print(contact["Name"])
    print(contact["Phone"])
    print(contact["Email"])

    print(" ")
