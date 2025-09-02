from contact import Contact, Message, ContactBook
from people import People


class Phone:
    def __init__(self, name):
        self.name = name
        self.contact_book = ContactBook()
        self.messages = []
        self.people = People(name)


# Create phone name
phone = Phone("MaiPhone")

ez = People("Ez", "Cousin")

# Add people
abigael_person = People("Abigael", "Sister")
peace_person = People("Peace", "Friend")
austin_person = People("Austin", "Colleague")
ez_person = People("Ez", "Cousin")
patience_person = People("Patience", "Neighbor")

# Add contacts
abigael = Contact("Abigael", "123-456-7890", "abigael123@gmail.com")
peace = Contact("Peace", "987-654-3210", "peace45@yahoo.com")
austin = Contact("Austin", "555-555-5555", "austin273@outlook.com")
ez = Contact("Ez", "444-444-4444", "ez67@gmail.com")
patience = Contact("Patience", "333-333-3333", "patience098@outlook.com")

# Add contacts to phone
phone.contact_book.add_contact(abigael)
phone.contact_book.add_contact(peace)
phone.contact_book.add_contact(austin)
phone.contact_book.add_contact(ez)
phone.contact_book.add_contact(patience)

# Send messages
msg1 = Message("Owner", abigael.name, "Hi Alice! How is mom?")
msg2 = Message("Owner", peace.name, "Hey Peace! Want to grab lunch?")
msg3 = Message("Owner", austin.name,
               "Hello Austin! Are we still on for the meeting?")
msg4 = Message("Owner", ez.name, "Yo Ez! Long time no see.")
msg5 = Message("Owner", patience.name,
               "Hi Patience! Can you help me with a blender?")
msg1.send_message()
msg2.send_message()
msg3.send_message()
msg4.send_message()
msg5.send_message()

# View contacts
print("Contacts:")
for c in phone.contact_book.view_contacts():
    c.display_contact()
    print()

# View messages
print("Messages:")
for msg in [msg1, msg2, msg3, msg4, msg5]:
    msg.display_message()
    print()
msg1 = Message("Owner", abigael, "Hi Alice! How is mom?")
msg2 = Message("Owner", peace, "Hey Peace! Want to grab lunch?")
msg3 = Message("Owner", austin,
               "Hello Austin! Are we still on for the meeting?")
msg4 = Message("Owner", ez, "Yo Ez! Long time no see.")
msg5 = Message("Owner", patience,
               "Hi Patience! Can you help me with a blender?")
msg1.send_message()
msg2.send_message()
msg3.send_message()
msg4.send_message()
msg5.send_message()
for m in message.view_messages():
    print(f"To: {m['to'].name}, Message: {m['content']}")
    print()
