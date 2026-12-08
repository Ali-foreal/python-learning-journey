class character():
    def __init__(self, name, health, defence, attack_power):
        self.name = name
        self.health = health
        self.defence = defence
        self.attack_power = attack_power
    
    def damge(self, target):
        damage = self.attack_power - target.defence
        target.health -= damage
        return f"targets remaining health = {target.health}"
        
    def heal(self):
       heal_points =int(input("healing points: "))
       self.health += heal_points
       return f"remaining health = {self.health}"
   
    def is_alive(self):
        if self.health > 0 :
            return f"alive"
        else:
            return f"dead"
        
        
class mage(character):
    def __init__(self, name, health, defence, attack_power, mana):
        self.mana = mana
        super().__init__(name, health, defence, attack_power)
        
    def fireball(self, target):
        if self.mana < 30:
            return f"not enough mana"
        else:   
            self.mana -= 30
            damage_took = (target.defence - 30)
            if (damage_took) < 0:
                target.health += damage_took
        return f"mana left : {self.mana}\ntargets health left : {target.health}"
                
class warior(character):
    def __init__(self, name, health, defence, attack_power, rage):
        self.rage = rage
        super().__init__(name, health, defence, attack_power)
    
    def heavy_attak(self, target):
        if self.rage < 20:
            return f"not enough rage"
        else:
            self.rage -= 20
            damage_took = (target.defence - 20)
            if (damage_took) < 0:
                target.health += damage_took
            return f"rage left : {self.rage}\ntargets health left : {target.health}"


ali =warior("ali", 500, 15, 50, 150)
mmd =character("mmd", 400, 0, 60)

print(ali.heavy_attak(mmd))
