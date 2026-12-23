class Animal:
    alive = []

    def __init__(
        self, name: str,
        health: int = 100,
        hidden: bool = False
    ) -> None:
        self.name = name
        self.health = health
        self.hidden = hidden
        Animal.alive.append(self)

    def __repr__(self) -> str:
        return (f"{{Name: {self.name}, "
                f"Health: {self.health}, Hidden: {self.hidden}}}")


class Carnivore(Animal):

    def bite(self, victim: Animal) -> None:
        if (isinstance(victim, Herbivore)
                and not victim.hidden
                and victim.health > 0
                and isinstance(self, Carnivore)):
            victim.health -= 50
            if victim.health <= 0 :
                Animal.alive.remove(victim)


class Herbivore(Animal):

    def hide(self) -> None:
        if not isinstance(self, Herbivore):
            return
        if not self.hidden:
            self.hidden = True
        else:
            self.hidden = False
