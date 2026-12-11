class Character:
    #initializes the needed variables that will be used on the main file
    def __init__(self, name, role, attack_power, health, potions):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = health
        self.potions = potions

    #Method provides the role, health, attack power, amount of potions and the name of the character, which is basically like a short paragraph
    def show_info(self):
        print(f" {self.name.title()} | {self.role.title()} | Health {self.health} | Attack {self.attack_power} | Potions {self.potions}")

    #This method attributes the attack to the target, so the target object will actually decrease in health
    def attack(self, target):
        if target.health == 0 or self.health == 0:
            if target.health == 0:
                print(f"The attack cannot happen because the target has no more health.")
            elif self.health == 0: 
                print(f"The attack cannot happen because the attacker has no more health.")
        else:
            target.health -= self.attack_power
            if target.health < 0:
                target.health = 0
            elif target.health == 0:
                print("The target was knocked out.")
        print(f"Attacker Name: {self.name} | Target Name: {target.name} | Target Health: {target.health}")

    #This method applies one potion to a character, if they aren't knocked out yet, so it will take away one potion from their inventory of potions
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

    #This method trains the character chosen byt he player, so the attack power will increase
    def train(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and must rest before training.")
        else:
            if self.attack_power + 5 > 50:
                self.attack_power = 50
            else:
                self.attack_power += 5
            print(f"{self.name} has trained and now has {self.attack_power} attack power.")

    #This method allows for the character to recover health
    def rest(self):
        if self.health + 30 > 100:
            self.health = 100
        else:
            self.health += 30
        print(f"{self.name} has rested and now has {self.health} health.")

    #This method allows for the player to change a chosen character's name
    def change_name(self, new_name):
        if new_name.strip() == "":
            print("Name cannot be empty.")
        else:
            self.name = new_name
        print(f"{self.name.title()} is the new name of the character.")

    #This method allows for the player to change the role of a chosen character
    def change_role(self, new_role):
        if new_role.strip().lower() == "warrior" or new_role.strip().lower() == "mage" or new_role.strip().lower() == "archer":
            self.role = new_role
        else:
            print("Error")
        print(f"{self.name.title()} is now a {self.role.title()}.")

    #This method allows the player to change the attack power of a chosen character
    def change_attack_power(self, new_power):
        if isinstance(new_power, int):
            if 1 <= int(self.attack_power) <= 50:
                self.attack_power = int(new_power)
                print(f"{self.name.title()} now has {self.attack_power} attack power.")
            else:
                print("Error: Attack power must be between 1 and 50.")
        else:
            print("Error: Attack power must be a whole number")


    


    
