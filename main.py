from Character import Character

nova = Character("Nova", "warrior", 48, 100, 2)
ember = Character("Ember", "mage", 25, 100, 2)
ash = Character("Ash", "archer", 15, 100, 2)

characters = [nova, ember, ash]
roles = ["warrior","mage","archer"]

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

control = False

while control == False:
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

    if choice == "1":
        for i in range(0,len(characters)):
            characters[i].show_info()
            
    elif choice == "2":
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        
        attacker = (input("Who do you want to choose to be the attacker?(write only the name):")).strip().lower()
        while attacker not in characters.name:
            print("Error: you must choose a character from the list")
            for num, char in enumerate(characters, start = 1):
                print(f"{num}. {char.name}")
            attacker = (input("Who do you want to choose to be the attacker?(write only the name):")).strip().lower()

        target = (input("Who do you want to attack?(write only the name):")).strip().lower()
        while target not in characters:
            print("Error: you must choose a character from the list")
            for num, char in enumerate(characters, start = 1):
                print(f"{num}. {char.name}")


        while target == attacker:
            print("Error")
            print("You can't attack yourself")
            target = input("Who do you want to attack?:")
        attacker.attack(target)

    elif choice == "3":
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        character = input("Who do you want to apply a potion to?:")
        character.use_potion()

    elif choice == "4":
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        character = input("Who do you want to apply a potion to?:")
        character.train()        

    elif choice == "5":
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        character = input("Who do you want to apply a potion to?:")
        character.rest()        

    elif choice == "6":
        print("Possible profiles to edit:")
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        character = (input("Choose a character to edit the profile of(not a number):")).strip().lower()

        while character not in characters:
            print("Error")
            character = (input("Choose a character(not a number):")).strip().lower()

        #control variable
        c = False
        while c == False:
            print("EDIT CHARACTER PROFILE")
            print("1. Change name")
            print("2. Change role")
            print("3. Change attack power")
            print("4. Return to main menu")
            ans = (input("What would you like to do?(choose a number):")).strip()

            v = ["1", "2", "3", "4"]

            while ans not in v:
                print("Error")
                print("EDIT CHARACTER PROFILE")
                print("1. Change name")
                print("2. Change role")
                print("3. Change attack power")
                print("4. Return to main menu")
                ans = (input("What would you like to do?(choose a number):")).strip()

            if ans == "1":
                new_name = (input("What would you like to change your character's name to?:")).strip()
                character.change_name(new_name)

            elif ans == "2":
                for i in range(0,len(roles)):
                    print(f"{i+1}. {roles[i]}")
                new_role = (input("What would you like to change your role to?(not a number):")).strip()
                while new_role not in roles:
                    print("Error")
                    new_role = (input("What would you like to change your role to?(not a number):")).strip()
                character.change_role(new_role)

            elif ans == "3":
                new_power = (input("What would you like to change your attack power to?(minimum power: 1, maximum power: 50):")).strip().lower()
                while new_power.isdigit() == False:
                    print("Error")
                    new_power = (input("What would you like to change your attack power to?(minimum power: 1, maximum power: 50):")).strip().lower()
                new_power = int(new_power)
                character.attack_power_change(new_power)

            elif ans == "4":
                c = True



    elif choice == "7":
        control = True





#Reflection questinos
# 1. What is the name of your class? Which three variables refer to objects created from it?
    #The name of my class is Character. The three variables that refer to objects created from it are ...
# 2. In nova.attack(ember), which object is self and which object is target?
    #In nova.attack(ember), nova is self and ember is target.
# 3. Why does Ash’s health stay the same when Nova attacks Ember?
    #Ash's health stays the same when Nova attacks Ember because the attack made by Nova is not directed towards Ash.
# 4. What happens if a character with 10 health takes 25 damage?
    #If a character with 10 health takes 25 damage, ...
# 5. After nova.change_name("Blaze"), why does the menu display Blaze even though the variable is still called nova?
    #After nova.change_name("Blaze"), the menu displays Blaze even though the variable is still called nova because ...

