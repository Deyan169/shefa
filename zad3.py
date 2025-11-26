class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality

    def print_info(self):
        print(f"{self.name} {self.family}, {self.nationality}")

person1 = Person("Ivan", "Ivanov", 30, "Bulgarian")
person2 = Person("Maria", "Petrova", 25, "Bulgarian")
person1.print_info()
person2.print_info()
