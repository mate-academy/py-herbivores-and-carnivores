class Animal:
    def __init__(self, name: str) -> None:
        self.name = name
        self.health = 0

    @property
    def alive(self) -> bool:
        return self.health >= 0

    def __repr__(self) -> str:
        return (
            f"Animal {self.name}. "
            f"Health: {self.health}"
        )

    def die(self) -> None:
        self.health = -1


class Herbivore(Animal):
    def eat(self, food: str) -> None:
        if not self.alive:
            return
        if food == "grass":
            self.health += 10
        else:
            self.die()

    def __repr__(self) -> str:
        return (
            f"Herbivore {self.name}. "
            f"Health: {self.health}"
        )


class Carnivore(Animal):
    def eat(self, prey: Herbivore) -> None:
        if not self.alive:
            return
        if prey.alive:
            self.health += 10
            prey.die()
        else:
            self.die()

    def __repr__(self) -> str:
        return (
            f"Carnivore {self.name}. "
            f"Health: {self.health}"
        )
