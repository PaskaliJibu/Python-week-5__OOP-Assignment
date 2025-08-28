# -------------------------
# Parent Class: Device
# -------------------------
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


# -------------------------
# Child Class: Smartphone
# -------------------------
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)
        self.storage = storage
        self._battery = battery   # Encapsulation

    # Getter and Setter for battery
    def get_battery(self):
        return self._battery

    def set_battery(self, new_battery):
        self._battery = new_battery

    # Methods
    def call(self, contact):
        return f"Calling {contact} from {self.model}..."

    def charge(self):
        return f"{self.model} is charging..."


# -------------------------
# Example Smartphones
# -------------------------
phone1 = Smartphone("Samsung", "S26", "256GB", "5000mAh")
phone2 = Smartphone("Google", "Pixel 9 Pro", "128GB", "4800mAh")

print(phone1.info())
print(phone2.call("Mom"))
print(phone1.charge())
print(f"{phone1.model} battery: {phone1.get_battery()}\n")


# -------------------------
# Polymorphism Demo 1: Animals
# -------------------------
class Animal:
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        return "Running"

class Bird(Animal):
    def move(self):
        return "Flying"

class Fish(Animal):
    def move(self):
        return "Swimming"


animals = [Dog(), Bird(), Fish()]
print("Animal Movements:")
for animal in animals:
    print(f"{animal.__class__.__name__} is {animal.move()}")
print()


# -------------------------
# Polymorphism Demo 2: Vehicles
# -------------------------
class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛴️"


vehicles = [Car(), Plane(), Boat()]
print("Vehicle Movements:")
for vehicle in vehicles:
    print(f"{vehicle.__class__.__name__} is {vehicle.move()}")

