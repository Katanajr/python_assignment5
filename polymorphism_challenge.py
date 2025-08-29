class Animal:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

class Dog(Animal):
    def move(self):
        print("Dog runs 🐕")

class Bird(Animal):
    def move(self):
        print("Bird flies 🐦")

class Fish(Animal):
    def move(self):
        print("Fish swims 🐠")

# Example usage
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()   # Each class prints its own version of move()
