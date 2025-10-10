# KamiStrain-assignment_6
# Student: Kamryn Strain
# Assignment 6: Contact Information Formatter
# Demonstrates mastery of string methods for data cleaning and formatting

contact_count = 0
contact = input("Enter contact information (format: name|phone|email|address): \n")

print("\n=== CONTACT DIRECTORY ===")

contacts_list = []
formatted_print = []

while contact.upper() != 'DONE':
    contacts_list.append(contact)
    contact = input()

for contact in contacts_list:
    info_tokens = contact.split("|")

    if len(info_tokens) < 4:
        print("Error; Include all four fields.")
        continue
    else:
        contact_count += 1
        user_name = info_tokens[0].strip()
        user_phone = info_tokens[1].strip()
        user_email = info_tokens[2].strip()
        user_address = info_tokens[3].strip()

        # NAME CLEANING
        cleaned_name = user_name.title()

        # PHONE NUMBER CLEANING
        digits_only = ""
        for char in user_phone:
            if char.isdigit():
                digits_only += char
        area_code = digits_only[:3]
        num_prefix = digits_only[3:6]
        lastfour_digits = digits_only[6:]

        cleaned_phone = f"({area_code}) {num_prefix}-{lastfour_digits}"

        # EMAIL CLEANING
        cleaned_email = user_email.lower()

        # ADDRESS CLEANING
        address_tokens = user_address.split()
        for i in range(len(address_tokens)):
            if len(address_tokens[i]) == 2 and address_tokens[i].isalpha():
                address_tokens[i] = address_tokens[i].upper()
            else:
                address_tokens[i] = address_tokens[i].capitalize()
        cleaned_address = " ".join(address_tokens)

        print(f"\nCONTACT {contact_count}:")
        print(f"{'Name:     '}{cleaned_name}")
        print("Phone:   ", cleaned_phone)
        print("Email:   ", cleaned_email)
        print("Address: ", cleaned_address)

        name_parts = cleaned_name.split()
        last_name = name_parts[-1]
        first_name = " ".join(name_parts[:-1])

        formatted_print.append(f"{last_name}, {first_name:<30} {cleaned_phone:<20}{cleaned_email}")

print("\n=== DIRECTORY SUMMARY ===")
print(f"Total contacts processed: {contact_count}")

print(f"\n=== FORMATTED FOR PRINTING ===")
for info in formatted_print:
    print(info)