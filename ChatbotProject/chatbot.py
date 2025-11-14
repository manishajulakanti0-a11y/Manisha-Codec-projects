import datetime
import random

print("Chatbot: Hello! I am your smart chatbot. Type 'quit' to exit.")

# List of jokes
jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the computer get cold? Because it forgot to close its Windows!",
    "Why did the math book look sad? Because it had too many problems!"
]

while True:
    user = input("You: ").lower()

    # Exit command
    if user == "quit":
        print("Chatbot: Goodbye! Have a wonderful day.")
        break

    # Greetings
    elif "hello" in user or "hi" in user:
        print("Chatbot: Hello Inaya! How can I help you today?")

    # Asking chatbot’s name
    elif "your name" in user:
        print("Chatbot: I am a chatbot created by Inaya using Python.")

    # Asking user’s name
    elif "my name" in user:
        print("Chatbot: Your name is Inaya. I remember!")

    # Ask time
    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Chatbot: The current time is", current_time)

    # Ask date
    elif "date" in user:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        print("Chatbot: Today is", today)

    # Tell a joke
    elif "joke" in user:
        print("Chatbot:", random.choice(jokes))

    # Simple calculator
    elif "add" in user:
        try:
            nums = user.split("add")[-1]
            num1, num2 = map(int, nums.split())
            print("Chatbot: The result is", num1 + num2)
        except:
            print("Chatbot: Please type like 'add 5 10'")

    elif "multiply" in user:
        try:
            nums = user.split("multiply")[-1]
            num1, num2 = map(int, nums.split())
            print("Chatbot: The result is", num1 * num2)
        except:
            print("Chatbot: Please type like 'multiply 3 4'")

    # Simple weather response (not live)
    elif "weather" in user:
        print("Chatbot: I can't check real weather, but it looks like a nice day!")

    # Default response
    else:
        print("Chatbot: You said -", user)
