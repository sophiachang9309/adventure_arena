class Character:
    def __init__(self, name, role, attack_power, health, potions):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = health
        self.potions = potions

    def show_info(self):
        print(f"{self.name} | {self.role} | Health {self.health} | Attack {self.attack_power} | Potions {self.potions}")

    def attack(self, target):
        if target.health == 0 or self.health == 0:
            if target.health == 0:
                print(f"The attack cannot happen because the target has no more health to deal damage to.")
            elif self.health == 0: 
                print(f"The attack cannot happen because the attacker has no more health to deal damage to.")
        else:
            target.health -= self.attack_power
            if target.health < 0:
                target.health = 0
            elif target.health == 0:
                print("The target was knocked out.")
        print(f"Attacker Name: {self.name} | Target Name: {target.name} | Target Health: {target.health}")

    def use_potion(self):
        if self.potions == 0:
            print(f"{self.name} has no more potions to use.")
        elif self.health == 0:
            print(f"{self.name} is knocked out and cannot administer a potion.")
        elif self.health == 100:
            print(f"{self.name} has full health and cannot use a potion.")
        else:
            self.potions -= 1
            if self.health + 25 > 100:
                self.health = 100
            else:
                self.health += 25
        print(f"Health: {self.health} | Potions: {self.potions}")

    def train(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and must rest before training.")
        else:
            if self.power + 5 > 50:
                self.power = 50
            else:
                self.power += 5

    def rest(self):
        if self.health + 30 > 100:
            self.health = 100
        else:
            self.health += 30

    def change_name(self, new_name):
        pass

    def change_rage(self,new_role):
        pass

    def change_attack_power(self, new_power):
        pass
    


    
