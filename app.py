# TASK 4: Simple AI Chatbot
def chatbot(user_input):
    responses = {
        "hi": "Hello! How can I help you?",
        "hello": "Hi there!",
        "services": "We provide cloud computing services.",
        "contact": "Email: services@codealpha.tech",
        "bye": "Goodbye! Have a nice day."
    }
    return responses.get(user_input.lower(), "Sorry, I didn't understand.")

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bot:", chatbot(user))
        break
    print("Bot:", chatbot(user))
