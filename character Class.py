class Character:
    def __init__(self, name, health, damage, defence):
        self.name = name
        self.health = health
        self.damage = damage
        self

    def attack(self):
        return f"{self.name} dealt {self.damage} points of damage"

    def damage_taken(self, damage):
        self.health -= damage

        if self.health <= 0:
            self.health = 0
            print(f"{self.name} took {damage} points of damage and died")
        else:
            print(f"{self.name} has {self.health} health left")

    def info(self):
        print(f"character name = {self.name}")
        print(f"character health = {self.health}")
        print(f"character damage = {self.damage}")

    def __str__(self):
        return f"name: {self.name} | power: {self.damage} | health: {self.health}"


