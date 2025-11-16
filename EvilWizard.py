import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  
                                           # "john" "The Dark Wizard"
    def attack(self, opponent): # ex. attack(player, wizard)
        # use isinstance() to check if an object belongs to a certain class or subclass
        # Determine damage for this attack without mutating the character's base attack_power
        if isinstance(self, Warrior):
            damage = random.randint(1, 25)
        elif isinstance(self, Mage):
            damage = random.randint(1, 35)
        elif isinstance(self, Archer):
            damage = random.randint(1, 35)
        elif isinstance(self, Paladin):
            damage = random.randint(1, 35)
        else:
            # default: use the character's attack_power attribute
            damage = self.attack_power

        # Apply damage to opponent's health but never below zero
        opponent.health = max(opponent.health - damage, 0)

        # Print information about the attack, the damage is accordingly to the instance class
        print(
            f"{self.name} attacks {opponent.name} for {damage} damage! "
            f"{opponent.name} now has {opponent.health} health."
        )
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!!!")

    # Heal method to restore health
    def heal(self, amount):
        if amount <= 0:
            print("Heal amount must be positive.")
            return
        
        self.health += amount
        if self.health > self.max_health:
            print(f"{self.health} most be less than {self.max_health}")
            return
        else:
            print(f"{self.name} has healed to {self.health}")

    # Display current stats of the character
    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
     def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    # Regenerate method to restore health each turn
    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer subclass of Character
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
    
    # Placeholder for Archer's special ability method
    def use_ability(self, opponent):
        ability = input("Choose an ability (quick_shot/Evade): ")
        if ability == "quick_shot":
            damage = random.randint(10, 30)
            opponent.health -= damage
            print(f"{self.name} uses Quick Shot on {opponent.name} for {damage} damage!")
        elif ability == "Evade":
            evade_chance = random.random()
            if evade_chance > 0.5:
                print(f"{self.name} successfully evades the next attack!")
            else:
                print(f"{self.name} failed to evade the attack.")
        else:
            print("Invalid ability choice.")
            
# Create Paladin subclass of Character
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    # Placeholder for Paladin's special ability method
    def use_ability(self, opponent):
        ability = input("Choose an ability (holy_strike/Divine_Shield): ")
        if ability == "holy_strike":
            damage = random.randint(15, 40)
            opponent.health -= damage
            print(f"{self.name} uses Holy Strike on {opponent.name} for {damage} damage!")
        elif ability == "Divine_Shield":
            self.health += 20
            if self.health > self.max_health:
                self.health = self.max_health
            print(f"{self.name} uses Divine Shield and heals to {self.health} health!")
        else:
            print("Invalid ability choice.")
# This method asks the user to choose a character and name's character 
# which create player instance object and return them to main
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return  Archer(name)   # Implement Archer class
    elif class_choice == '4':
        return  Paladin(name) # Implement Paladin class
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# This method receives each of the player and wizard instance object.
# display a true condition and asks the user to choose a Based Battle.
# also The evil wizard regenerate health and attack the player after each turn.
# finally display defeated message for each player and wizard
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")
        print("5. Choose Different Character")
        print("6. Quit Game")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            if isinstance(player, (Archer, Paladin)):
                player.use_ability(wizard)
            else:
                print("This class has no special ability")
        elif choice == '3':
            amount = int(input("Enter amount to heal: "))
            player.heal(amount)
        elif choice == '4':
            player.display_stats()
        elif choice == '5':
            player = create_character()
        elif choice == '6':
            print("Quitting game. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

        # the wizard keeps attacking every turn
        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break
    
        if wizard.health <= 0:
            print(f"The wizard {wizard.name} has been defeated by {player.name}!")
# display each of the player and wizard object on the battle method
def main():
    player = create_character() # ex. Warrior("Alice")
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard) #ex. battle(Warrior("Alice"),EvilWizard("The Dark Wizard"))

if __name__ == "__main__":
    main()
     
