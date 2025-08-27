class Character:
    def __init__(self, name, origin, power_level):
        self.name = name
        self.origin = origin
        self._power_level = power_level  # Encapsulated attribute

    def display_info(self):
        print(f"{self.name} from {self.origin} has a power level of {self._power_level}.")

    def boost_power(self, amount):
        self._power_level += amount
        print(f"{self.name}'s power level boosted to {self._power_level}!")


class Superhero(Character):
    def __init__(self, name, origin, power_level, superpower, alias):
        super().__init__(name, origin, power_level)
        self.superpower = superpower
        self.alias = alias

    def use_power(self):
        print(f"{self.alias} uses {self.superpower}! 💥")


class Villain(Character):
    def __init__(self, name, origin, power_level, evil_plan):
        super().__init__(name, origin, power_level)
        self.evil_plan = evil_plan

    def execute_plan(self):
        print(f"{self.name} executes their evil plan: {self.evil_plan} 😈")


hero = Superhero("Amani", "Kampala", 85, "Data Manipulation", "CodeStorm")
villain = Villain("Dr. Glitch", "Dark Web", 90, "Corrupt all digital archives")

hero.display_info()
hero.use_power()
hero.boost_power(10)

villain.display_info()
villain.execute_plan()




#assignment2



class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("Flying through the sky")

class Boat(Vehicle):
    def move(self):
        print("Sailing across the water")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling down the lane")

def travel(vehicle):
    vehicle.move()


vehicles = [Car(), Plane(), Boat(), Bicycle()]
for v in vehicles:
    travel(v)
