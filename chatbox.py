import re

def chatbot_response(user_input):
    user_input = user_input.lower()
    # Pattern 1: greetings
    if re.search(r"\b(hi|hello|hey)", user_input):
        return "Hello! Howo can i help you today?"
    # pattern 2: Asling for name
    elif re.search(r"\b(your name|who are you)\b", user_input):
        return "I am a simple regex-based chatbot🤖"
    # pattern 3: Asking how it is
    elif re.search(r"\b(how are you| how is it going)\b", user_input):
        return "I am just a code, bit i am feeling funtioner"
    # pattern 4: Asking for date and time
    elif re.search(r"\b(time|current time)\b", user_input):
        from datetime import datetime
        return "The current time is {datetime.now().strftime('%H:%M:%S')}."
    
    # pattern 5: Goodbye
    elif re.search(r'\b(bye|goodbye|see you)\b', user_input):
        return "Goodbye! Have a great day! 👋"
    
    # Default response
    else:
        return "Sorry, I didn’t quite get that. Can you rephrase?"


print("Chatbot: Hi! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    if re.search(r"\b(bye|exit|quit)\b", user_input.lower()):
        print("Chatbot: Bye! 👋")
        break
    print("Chatbot:", chatbot_response(user_input))