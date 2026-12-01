class Animal:

    alive = []

    def __init__(self, name: str, health: int = 100, hidden: bool = False) -> None:
        self.health = health
        self.name = name
        self.hidden = hidden
        if self.health > 0 and self not in Animal.alive:
            Animal.alive.append(self)


    # def __str__(self) -> None:
    #     return f'Name: {self.name}, Health: {self.health}, Hidden: {self.hidden}'

    def __repr__(self) -> None:
        return f'{{Name: {self.name}, Health: {self.health}, Hidden: {self.hidden}}}'

class Herbivore(Animal):
    def hide(self):
        if self.hidden:
            self.hidden = False
        else:
            self.hidden = True

class Carnivore(Animal):
    def bite(self, animal: Animal) -> None:
        if isinstance(animal, Herbivore):
            if animal.hidden == False:
                animal.health -= 50
            if animal.health <= 0:
                Animal.alive.remove(animal)