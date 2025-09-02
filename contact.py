from apps import App


class Contact(App):
    def __init__(self, name, number, email):
        self.name = name
        self.number = number
        self._email = email

    def get_email(self):
        return self._email

    def display_contact(self):
        print(f"Name: {self.name}, Number: {self.number}, Email: {self._email}")


class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact):
        if isinstance(contact, Contact):
            self.contacts.append(contact)
            print(f"Contact {contact.name} added.")
        else:
            print("Invalid contact.")

    def view_contacts(self):
        return self.contacts


class Message(App):
    def __init__(self, sender, receiver, content):
        self.sender = sender
        self.receiver = receiver
        self.content = content

    def send_message(self):
        print(
            f"Message sent from {self.sender} to {self.receiver}: {self.content}")

    def receive_message(self):
        print(
            f"Message received by {self.receiver} from {self.sender}: {self.content}")

    def display_message(self):
        print(
            f"From: {self.sender}, To: {self.receiver}, Content: {self.content}")
