from person import Person   
class People(Person):
 def __init__(self, name, relationship=None):
    super().__init__(name, relationship)
    self.people = []

 def add_person(self, person):
    self.people.append(person)

 def display_all(self):
    for person in self.people:
        person.display_person()