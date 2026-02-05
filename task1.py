
contacts = {
    "Rahul": "9876543210",
    "Ananya": "9123456780",
    "Kiran": "9988776655"
}


contacts["Meera"] = "9012345678"


contacts["Rahul"] = "9999999999"

existing_contact = contacts.get("Ananya", "Contact not found")
non_existing_contact = contacts.get("Ravi", "Contact not found")


print("Safe Lookups:")
print("Ananya:", existing_contact)
print("Ravi:", non_existing_contact)

print("\nContact List:")


for name, phone in contacts.items():
    print(f"Contact: {name} | Phone: {phone}")
