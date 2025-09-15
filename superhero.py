# Parent Class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"I am {self.name}, protector of {self.city}!")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

# Child Class (Inheritance)
class FlyingHero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)
        self.flight_speed = flight_speed

    # Method overriding (Polymorphism)
    def use_power(self):
        print(f"{self.name} soars through the skies at {self.flight_speed} km/h using {self.power}!")

# Creating objects
hero1 = Superhero("Shadow Knight", "Invisibility", "Gotham")
hero2 = FlyingHero("Sky Falcon", "Wind Control", "Metropolis", 500)

# Testing methods
hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()
