class Dog:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Woof! Woof!")

    def birthday(self):
        self.age = self.age + 1
        print("Happy Birthday! " + self.name + " is now " + str(self.age) + " years old.")

    def output(self):
        print("Dog Name: " + self.name + ", Age: " + str(self.age))

if __name__ == "__main__":
    my_dog = Dog("Max", 5)
    my_dog.bark()
    my_dog.birthday()
    my_dog.output()