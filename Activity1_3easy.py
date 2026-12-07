import random

# Destination data
destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

# Jokes
jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]


# Travel recommendation
def recommend():
    print("\nTravelBot: Beaches, mountains, or cities?")
    choice = input("You: ").lower().strip()

    if choice in destinations:
        place = random.choice(destinations[choice])

        print("TravelBot: How about", place, "?")
        answer = input("TravelBot: Do you like it? (yes/no): ").lower().strip()

        if answer == "yes":
            print("TravelBot: Great! Enjoy your trip!")
        else:
            print("TravelBot: Let's try again.")
            recommend()
    else:
        print("TravelBot: I don't understand that choice.")
        recommend()


# Packing tips
def packing_tips():
    location = input("TravelBot: Where are you going? ").strip()
    days = input("TravelBot: How many days? ").strip()

    print("\nTravelBot: Packing tips for", days, "days in", location)
    print("- Pack enough clothes.")
    print("- Bring your charger.")
    print("- Check the weather.")
    print("- Take important documents.")


# Tell a joke
def tell_joke():
    print("TravelBot:", random.choice(jokes))


# Help menu
def show_help():
    print("\nYou can say:")
    print("- recommendation")
    print("- packing")
    print("- joke")
    print("- help")
    print("- exit")


# Main chatbot
def chat():
    print("Hello! I'm TravelBot.")

    name = input("What is your name? ")
    print("Nice to meet you,", name + "!")

    show_help()

    while True:
        user_input = input("\n" + name + ": ").lower().strip()

        if "recommend" in user_input:
            recommend()

        elif "pack" in user_input:
            packing_tips()

        elif "joke" in user_input or "funny" in user_input:
            tell_joke()

        elif "help" in user_input:
            show_help()

        elif "exit" in user_input or "bye" in user_input:
            print("TravelBot: Safe travels! Goodbye!")
            break

        else:
            print("TravelBot: Sorry, I don't understand.")


# Start the chatbot
chat()