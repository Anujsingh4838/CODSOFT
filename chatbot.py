
import re
import random
from datetime import datetime

bot_name = "SmartBot"
user_name = ""

responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hi there! What can I do for you?",
        "Hey! Nice to talk to you."
    ],
    "how_are_you": [
        "I am doing great. Thanks for asking!",
        "I am fine. How are you?",
        "I am just a program, but I am working perfectly!"
    ],
    "bye": [
        "Goodbye! Have a nice day.",
        "Bye! See you again.",
        "Take care!"
    ],
    "thanks": [
        "You're welcome!",
        "No problem!",
        "Happy to help!"
    ],
    "unknown": [
        "Sorry, I did not understand that.",
        "Can you say that in another way?",
        "I am still learning. Please ask something else."
    ]
}

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s+\-*/().]", "", text)
    return text.strip()

def calculate(expression):
    try:
        expression = re.sub(r"[^0-9+\-*/(). ]", "", expression)
        result = eval(expression)
        return f"The answer is {result}"
    except:
        return "Sorry, I could not calculate that."

def chatbot_reply(user_input):
    global user_name

    text = clean_text(user_input)

    # exit
    if text in ["bye", "exit", "quit", "goodbye"]:
        return random.choice(responses["bye"]), True

    # greetings
    if re.search(r"\b(hi|hello|hey|namaste|hii)\b", text):
        return random.choice(responses["greeting"]), False

    # asking bot condition
    if "how are you" in text or "how r u" in text:
        return random.choice(responses["how_are_you"]), False

    # thanks
    if "thank" in text or "thanks" in text:
        return random.choice(responses["thanks"]), False

    # bot name
    if "your name" in text or "who are you" in text:
        return f"My name is {bot_name}. I am a rule-based chatbot.", False

    # user name storing
    match = re.search(r"my name is (\w+)", text)
    if match:
        user_name = match.group(1).capitalize()
        return f"Nice to meet you, {user_name}!", False

    if "what is my name" in text:
        if user_name:
            return f"Your name is {user_name}.", False
        else:
            return "I don't know your name yet. Tell me like: my name is Anuj", False

    # time
    if "time" in text:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}.", False

    # date
    if "date" in text or "day" in text:
        current_date = datetime.now().strftime("%d %B %Y, %A")
        return f"Today is {current_date}.", False

    # calculator
    if "calculate" in text or "solve" in text:
        return calculate(text), False

    if re.fullmatch(r"[0-9+\-*/(). ]+", text):
        return calculate(text), False

    # study help
    if "study" in text or "exam" in text or "college" in text:
        return "Study in small parts, revise daily, and practice questions. Consistency is more important than studying all night.", False

    # chatbot explanation
    if "chatbot" in text:
        return "A chatbot is a program that talks with users. This one uses rules and pattern matching to reply.", False

    # emotions
    if "sad" in text or "upset" in text or "depressed" in text:
        return "I am sorry you feel that way. Try taking a short break, drinking water, and talking to someone you trust.", False

    if "happy" in text or "excited" in text:
        return "That's great! I am happy for you.", False

    # jokes
    if "joke" in text:
        jokes = [
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why was the math book sad? Because it had too many problems."
        ]
        return random.choice(jokes), False

    # food
    if "food" in text or "eat" in text or "hungry" in text:
        return "You should eat something healthy like fruits, curd, eggs, paneer, dal, or rice depending on your diet.", False

    # motivation
    if "motivate" in text or "motivation" in text:
        return "Start small. Even 30 minutes of focused work today is better than waiting for the perfect mood.", False

    # help menu
    if "help" in text:
        return """I can talk about:
- greetings
- time and date
- simple calculator
- study advice
- programming
- jokes
- motivation
- basic emotions
- your name memory

Try: calculate 20 + 30 * 2""", False

    # default
    return random.choice(responses["unknown"]), False


print("SmartBot: Hello! I am an advanced rule-based chatbot.")
print("SmartBot: Type 'help' to see what I can do.")
print("SmartBot: Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    reply, should_exit = chatbot_reply(user_input)

    print("SmartBot:", reply)

    if should_exit:
        break
    