import colorama
from colorama import Fore,Style
from textblob import TextBlob

colorama.init()
print(f"{Fore.CYAN}🎁Welcome to Sentiment Spy!🎁{Style.RESET_ALL}")
user_name=input(f"{Fore.MAGENTA} Please enter your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name="Mystery Agent"
conversation_history =[]
print(f"\n{Fore.CYAN}Hello Agent{user_name}!")
print(f"Type a sentence and I will analyse the sentence using TextBlob and show you the sentiment.🔍🔬🔎 ")
print(f"Type{Fore.YELLOW}reset{Fore.CYAN},{Fore.YELLOW}history{Fore.CYAN}or{Fore.YELLOW}exit{Fore.CYAN}to quit{Style.RESET_ALL}\n")
while True:
    user_input=input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()
    if not user_input:
        print(f"{Fore.RED}Please enter some text or a valid command{Style.RESET_ALL}")
        continue