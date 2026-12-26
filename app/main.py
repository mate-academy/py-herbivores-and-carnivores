class Animal:
    def __init__(self, name: str, health: int) -> None:
        self.name = name
        self.health = health

    def eat(self, food: str) -> None:
        print(f"{self.name} is eating {food}.")
        self.health += 10


class Herbivore(Animal):
    def eat(self, food: str) -> None:
        if food == "grass":
            super().eat(food)
        else:
            print(f"{self.name} is herbivore, it can't eat {food}.")


class Carnivore(Animal):
    def eat(self, food: str) -> None:
        if food == "meat":
            super().eat(food)
        else:
            print(f"{self.name} is carnivore, it can't eat {food}.")
