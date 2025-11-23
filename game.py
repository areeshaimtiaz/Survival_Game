import random 

health = 100
hunger = 100
turns = 0
is_Playing = True

class Place:
    def __init__(self, name, message, hunger, health):
        self.name = name
        self.message = message
        self.hunger = hunger
        self.health = health

places = [
    Place("Desert", "You struggle to find food in the desert", -20, -20),
    Place("Grassland", "You find food in the grassland", 5, 0),
    Place("Mountain", "You freeze in the mountain", -30, -5),
    Place("Cave", "You recover some health", -5, 10),
    Place("Ocean", "You are shipwrecked and struggle to find food", -20, -20)
]

print("Welcome to Survival Game!")
        
while is_Playing:
    # This will randomly pick places
    first = random.choice(places)
    second = random.choice(places)

    turns += 1

    print(f"Health: {health}")
    print(f"Hunger: {hunger}")
    print(f"Current Turn: {turns}")

    while True:
        print("Please choose an option")
        print(f"1: {first.name}")
        print(f"2: {second.name}")
        choice = input("Enter a number: ")

        if choice == "1":
            hunger += first.hunger
            health += first.health
            print(first.message)
            break
        elif choice == "2":
            hunger += second.hunger
            health += second.health
            print(second.message)
            break
        else: # to check if user typed in the wrong input
            print("Invalid Option. Please choose 1 or 2")

    if hunger <= 0 or health <=0:
        print("Game Over :(")
        is_Playing = False

    if hunger > 100:
        hunger = 100
    
    if health > 100:
        health = 100


