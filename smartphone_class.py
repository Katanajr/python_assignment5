# Base Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = 100  # Default battery level

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.brand} {self.model} charged to {self.battery}%")

    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB) - Battery: {self.battery}%"

# Derived Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu_power):
        super().__init__(brand, model, storage)
        self.gpu_power = gpu_power

    def play_game(self, game):
        if self.battery > 10:
            self.battery -= 10
            print(f"{self.brand} {self.model} is playing {game} 🎮 (GPU: {self.gpu_power})")
        else:
            print(f"{self.brand} {self.model} has low battery! Please charge.")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
phone2 = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")

print(phone1)
phone1.make_call("0723456789")
phone1.charge(20)

print(phone2)
phone2.play_game("Call of Duty")
phone2.charge(50)
