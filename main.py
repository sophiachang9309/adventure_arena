from Character import Character

#Creates the characters, it provides the name, role, attack_power
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

#list of the three Character objects
characters = [nova, ember, ash]
#list of the roles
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

#control variable that allows the user to get out of the loop of the code
control = False

#Loops until the user chooses 7, which is to exit from the loop
while control == False:
    #adventure menu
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
    #valid choices
    valid_choices = ["1","2","3","4","5","6","7"]

    #functions if the choice is not a valid answer
    if choice not in valid_choices:
        print("Error")

    #option 1, views all characters
    if choice == "1":
        #prints out all characters' info
        for i in range(0,len(characters)):
            characters[i].show_info()

    #option 2, attacks another character
    elif choice == "2":
        #prints all of the possible characters
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name.title()}")

        #asks the user to choose who should be the attacker
        attacker = (input("Who do you want to choose to be the attacker?(write the number):")).strip()
        
        #checks whether the user's choice of numbers are valid
        if attacker not in ["1", "2", "3"]:
            #error message
            print("Error: you must choose a character from the list")

        #processes when the user's answer for attacker is a valid one
        else:
            #asks the user to choose a target
            target = (input("Who do you want to attack?(write the number):")).strip()
            
            #checks if the user chose an invalid number or the same number as the attacker
            if target not in ["1", "2", "3"] or target == attacker:
                #functions when the target isn't within the valid choices
                if target not in ["1", "2", "3"]:
                    #error message
                    print("Error: you must choose a character from the list")
         
                #functions when the user chooses the same number as the attacker
                if target == attacker:
                    #error message
                    print("Error")
                    print("You can't attack yourself")

            #processes if the choice is a valid one
            else:
                #initiates the attack method and 1 is subtracted because the number doesn't match the actual index that it's supposed to correspond to
                characters[int(attacker) - 1].attack(characters[int(target) - 1])

    #option 3 from the addventure menu, a character uses a potion
    elif choice == "3":
        #lists all of the characters
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        #asks the user to choose from the list
        character = (input("Who do you want to apply a potion to?(choose a number):")).strip()
        #checks whether the choice from the menu is a valid one
        if character not in ["1","2","3"]:
            #error message
            print("Error: you must choose a character from the list")
        #processes if the choice is a valid one
        else:
            #allows the character to use a potion
            characters[int(character)-1].use_potion()

    #option 4 from the adventure menu, trains a character
    elif choice == "4":
        #lists all of the possible characters to train
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        #asks the user to choose who should be trained
        character = (input("Who do you want to train?(choose a number):")).strip()
        #checks whether the choice from the menu is a valid one
        if character not in ["1","2","3"]:
            #error message
            print("Error: you must choose a character from the list")
            
        #processes if the choice is a valid one
        else:    
            #allows the character to train
            characters[int(character)-1].train()

    #rests a character, option 5 of the game menu
    elif choice == "5":
        #lists all of the possible characters to rest
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        #asks the user to choose who should rest
        character = (input("Who do you want to rest?(choose a number):")).strip()
        #checks whether the choice from the menu is a valid one
        if character not in ["1","2","3"]:
            #error message
            print("Error: you must choose a character from the list")
        
        #processes if the choice is a valid one
        else:
            #allows the character to train
            characters[int(character)-1].rest()

    #option 6 of the game menu, edits the character's profile
    elif choice == "6":
        #list of all possible characters
        print("Possible profiles to edit:")
        for num, char in enumerate(characters, start = 1):
            print(f"{num}. {char.name}")
        #asks the user to choose from the list of names
        character = (input("Choose a character to edit the profile of(choose a number):")).strip()

        #checks whether the choice from the menu is a valid one
        if character not in ["1","2","3"]:
            #error message
            print("Error: you must choose a character from the list")

        #processes if the choice is a valid one
        else:
            #converts the number to its corresponding name
            character = characters[int(character)-1]
            #menu to be able to choose what part of the profile will be edited
            print("EDIT CHARACTER PROFILE")
            print("1. Change name")
            print("2. Change role")
            print("3. Change attack power")
            print("4. Return to main menu")
            #Asks the user to choose from the list 
            ans = (input("What would you like to do?(choose a number):")).strip()
            #all of the valid menu choices
            v = ["1", "2", "3", "4"]

            #checks whether the choice from the menu is a valid one
            if ans not in v:
                #error message
                print("Error: choose a valid number from the list")

            #changes the character's name
            if ans == "1":
                #asks the user for the new name
                new_name = (input("What would you like to change your character's name to?:")).strip()
                #goes throught he change_name method
                character.change_name(new_name)
                #displays all of the character's info
                character.show_info()

            #changes the character's role
            elif ans == "2":
                #lists all of the possible roles
                for i in range(0,len(roles)):
                    print(f"{i+1}. {roles[i]}")
                #asks the user to choose a role from the menu
                new_role = (input("What would you like to change your role to?(not a number):")).strip().lower()
                #checks whether the choice from the menu is a valid one
                if new_role not in roles:
                    #error message
                    print("Error: Invalid role choice")
                #processes if the choice is a valid one
                else:
                    #intitializes the change_role method
                    character.change_role(new_role)
                    #displays all of the character's info
                    character.show_info()

            #changes the character's attack_power
            elif ans == "3":
                #asks the user to choose the attack power that's between 1 and 50 inclusive
                new_power = (input("What would you like to change your attack power to?(minimum power: 1, maximum power: 50):")).strip()
                #checks whether the choice from the menu is a valid one
                if new_power.isdigit() == False:
                    #error message
                    print("Error: Invalid attack power choice")
                #processes if the choice is a valid one
                else:
                    #initializes the change_attack_power method
                    character.change_attack_power(int(new_power))
                    if 1 <= int(new_power) <= 50:
                        #displays all of the character's info
                        character.show_info()

    #exits the adventure menu
    elif choice == "7":
        #goodbye message
        print("ADIOS!!! I appreciate your time on this program!")
        control = True





#Reflection questinos
# 1. What is the name of your class? Which three variables refer to objects created from it?
    #The name of my class is Character. The three variables that refer to objects created from it are ash, nova, and ember.
# 2. In nova.attack(ember), which object is self and which object is target?
    #In nova.attack(ember), nova is self and ember is target.
# 3. Why does Ash’s health stay the same when Nova attacks Ember?
    #Ash's health stays the same when Nova attacks Ember because the attack made by Nova is not directed towards Ash.
# 4. What happens if a character with 10 health takes 25 damage?
    #If a character with 10 health takes 25 damage, the character's health will be set to 0. 
# 5. After nova.change_name("Blaze"), why does the menu display Blaze even though the variable is still called nova?
    #After nova.change_name("Blaze"), the menu displays Blaze even though the variable is still called nova because the saves name for nova's profile is now going to be "Blaze," and the menu prints the saved name.

