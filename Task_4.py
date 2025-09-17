import random

def chatbot():
    print("Chatbot 🤖: Hello! I’m a simple chatbot. Type 'bye' to exit.\n")

    responses = {
        "hello": ["Hi!", "Hello there!", "Hey! How’s it going?"],
        "hi": ["Hi!", "Hey!", "Hello!"],
        "hey": ["Hey!", "Hi there!", "Hello!"],
        "how are you": ["I'm fine, thanks!", "Doing great, how about you?", "All good here!"],
        "bye": ["Goodbye! Take care 😊", "See you soon!", "Bye! Have a nice day!"]
    }

    # Dictionary to store user info
    user_info = {}

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in responses:
            print("Chatbot 🤖:", random.choice(responses[user_input]))
            if user_input == "bye":  # exit loop when user says bye
                break

        elif user_input == "set info":
            # Collect user info
            name = input("Chatbot 🤖: What is your name? ")
            age = input("Chatbot 🤖: How old are you? ")
            hobby = input("Chatbot 🤖: What’s your favorite hobby? ")

            user_info["name"] = name
            user_info["age"] = age
            user_info["hobby"] = hobby

            print("Chatbot 🤖: Got it! Your info has been saved ✅")

        elif user_input == "my info":
            if user_info:
                print(f"Chatbot 🤖: Here’s what I know about you:\n"
                      f"- Name: {user_info['name']}\n"
                      f"- Age: {user_info['age']}\n"
                      f"- Hobby: {user_info['hobby']}")
            else:
                print("Chatbot 🤖: You haven’t told me anything yet. Type 'set info' to add your details.")

        elif user_input in ["what's my name", "whats my name", "tell me my name"]:
            if "name" in user_info:
                print(f"Chatbot 🤖: Your name is {user_info['name']}!")
            else:
                print("Chatbot 🤖: I don’t know your name yet. Type 'set info' to tell me.")

        else:
            print("Chatbot 🤖: Sorry, I don’t understand that. Try saying 'hello', 'set info', 'my info', or 'bye'.")

# Run chatbot
chatbot()
