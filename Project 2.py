import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN}Welcome to Sentiment Spy!{Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name = "Mystery Agent"

conversation_history = []

print(f"\n{Fore.CYAN}Hello, Agent {user_name}!{Style.RESET_ALL}")
print("Type a sentence and I’ll analyze its sentiment.")
print(f"{Fore.YELLOW}reset{Fore.CYAN}, {Fore.YELLOW}history{Fore.CYAN}, or {Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED}Please enter something.{Style.RESET_ALL}")
        continue

    if user_input.lower() == 'exit':
        print(f"\n{Fore.BLUE}Final Sentiment Report:{Style.RESET_ALL}")

        if not conversation_history:
            print("No data yet.")
        else:
            pos = sum(1 for x in conversation_history if x[2] == "Positive")
            neg = sum(1 for x in conversation_history if x[2] == "Negative")
            neu = sum(1 for x in conversation_history if x[2] == "Neutral")

            total = len(conversation_history)

            print(f"Total entries: {total}")
            print(f"{Fore.GREEN}Positive: {pos}{Style.RESET_ALL}")
            print(f"{Fore.RED}Negative: {neg}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Neutral: {neu}{Style.RESET_ALL}")

        print(f"\nSee you later, Agent {user_name}. 🕵️")
        break

    elif user_input.lower() == 'reset':
        conversation_history.clear()
        print(f"{Fore.CYAN}History cleared.{Style.RESET_ALL}")
        continue

    elif user_input.lower() == 'history':
        if not conversation_history:
            print(f"{Fore.YELLOW}No history yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}Conversation History:{Style.RESET_ALL}")
            for i, (text, polarity, sentiment) in enumerate(conversation_history, start=1):

                if sentiment == 'Positive':
                    color = Fore.GREEN
                    emoji = '😊'
                elif sentiment == 'Negative':
                    color = Fore.RED
                    emoji = '😞'
                else:
                    color = Fore.YELLOW
                    emoji = '😐'

                print(f"{i}. {color}{emoji} {text} | {polarity:.2f} ({sentiment}){Style.RESET_ALL}")
        continue

    polarity = TextBlob(user_input).sentiment.polarity

    if polarity > 0.25:
        sentiment = 'Positive'
        color = Fore.GREEN
        emoji = '😊'
    elif polarity < -0.25:
        sentiment = 'Negative'
        color = Fore.RED
        emoji = '😞'
    else:
        sentiment = 'Neutral'
        color = Fore.YELLOW
        emoji = '😐'

    conversation_history.append((user_input, polarity, sentiment))

    print(f"{color}{emoji} {polarity:.2f} ({sentiment}){Style.RESET_ALL}")