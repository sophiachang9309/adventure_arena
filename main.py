from Character import Character

nova = Character("Nova", "warrior", 48, 100, 2)
ember = Character("Ember", "mage", 25, 100, 2)
ash = Character("Ash", "archer", 15, 100, 2)

characters = [nova, ember, ash]

# nova.attack(ember)
# ember.use_potion()
# ember.attack(ash)
# ember.attack(ash)
# ember.attack(ash)
# ember.attack(ash)
# ash.use_potion()
# ash.attack(ember)
# ash.rest()
# nova.train()
# ember.attack(nova)
# nova.change_name(input("Enter a new name for Nova:"))
# nova.change_role(input("What role would you like to change to?:"))
# nova.show_info()

print("ADVENTURE ARENA")
print()
print("1. View all characters")
print("2. Attack another character")
print("3. Use a potion")
print("4. Train a character")
print("5. Rest a character")
print("6. Edit a character's profile")
print("7. Exit")

#asks user for choice from menu
choice = (input("Enter your choice: ")).strip()
valid_choices = ["1","2","3","4","5","6","7"]

#functions if the choice is not a valid answer
while choice not in valid_choices:
    print("Error")
    choice = input("Enter your choice: ").strip()

int(choice)

while choice != 7:
    if choice == 1:
        pass

    elif choice == 2:
        pass

    elif choice == 3:
        pass

    elif choice == 4:
        pass

    elif choice == 5:
        pass

    elif choice == 6:
        pass


