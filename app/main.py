class Animal: 
    alive = []
    def __init__(self):
        Animal.alive.append(self)
        self.hidden = False
        self.health = 100

    def __repr__(self):
        return f"{{Name: {self.name}, Health: {self.health}, Hidden: {self.hidden}}}"


class Carnivore(Animal): 
    def __init__(self, name):
        super().__init__()
        self.name = name

    def bite( self, animal): 
        if isinstance(animal, Herbivore) and animal.hidden == False: 
            animal.health //= 2
            if animal.health == 0: 
                Animal.alive.remove(animal) 


class Herbivore(Animal): 
    def __init__(self, name): 
        super().__init__()
        self.name = name

    def hide(self): 
        self.hidden = not self.hidden


