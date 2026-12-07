import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(Fore.CYAN + "🐍 Welcome to Sentiment Spy! 🐍" + Style.RESET_ALL)

user_name = input("Enter your name: ").strip()

if user_name == "":
    user_name = "Mystery Agent"
else:
    print("Nice to meet you!")

conversation_history = []

print(Fore.CYAN + "\nHello, Agent", user_name)
print("Type a sentence and I will check its sentiment.")
print("Type reset, history, or exit.\n" + Style.RESET_ALL)

while True:
    user_input = input(Fore.GREEN + ">> " + Style.RESET_ALL).strip()

    if user_input == "":
        print(Fore.RED + "Please enter something!" + Style.RESET_ALL)
        continue

    if user_input.lower() == "exit":
        print(Fore.BLUE + "Goodbye, Agent " + user_name + "! 😊" + Style.RESET_ALL)
        break

    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(Fore.CYAN + "History has been cleared!" + Style.RESET_ALL)
        continue

    elif user_input.lower() == "history":
        if len(conversation_history) == 0:
            print(Fore.YELLOW + "No history yet." + Style.RESET_ALL)
        else:
            print(Fore.CYAN + "\nConversation History:" + Style.RESET_ALL)

            for number, item in enumerate(conversation_history, start=1):
                text = item[0]
                polarity = item[1]
                sentiment = item[2]

                if sentiment == "Positive":
                    emoji = "😊"
                    color = Fore.GREEN
                elif sentiment == "Negative":
                    emoji = "😞"
                    color = Fore.RED
                else:
                    emoji = "😐"
                    color = Fore.YELLOW

                print(color + str(number) + ". " + emoji + " " + text + " | Polarity: " + str(round(polarity, 2)) + " | " + sentiment + Style.RESET_ALL)

        continue

    polarity = TextBlob(user_input).sentiment.polarity

    if polarity > 0.25:
        sentiment = "Positive"
        emoji = "😊"
        color = Fore.GREEN

    elif polarity < -0.25:
        sentiment = "Negative"
        emoji = "😞"
        color = Fore.RED

    else:
        sentiment = "Neutral"
        emoji = "😐"
        color = Fore.YELLOW

    conversation_history.append((user_input, polarity, sentiment))

    print(color + emoji + " " + sentiment + " sentiment detected! Polarity: " + str(round(polarity, 2)) + Style.RESET_ALL)