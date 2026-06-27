
print("=" * 50)
print("       WELCOME TO RULE-BASED AI CHATBOT")
print("=" * 50)
print("Hello! I am RuleBot.")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower().strip()

    if user == "hello":
        print("Bot: Hello! Nice to meet you.")

    elif user == "hi":
        print("Bot: Hi! How are you today?")

    elif user == "hey":
        print("Bot: Hey! Welcome.")

    elif user == "good morning":
        print("Bot: Good Morning! Have a great day.")

    elif user == "good afternoon":
        print("Bot: Good Afternoon!")

    elif user == "good evening":
        print("Bot: Good Evening!")

    elif user == "how are you":
        print("Bot: I am doing great. Thanks for asking!")

    elif user == "what is your name":
        print("Bot: My name is RuleBot.")

    elif user == "who created you":
        print("Bot: I was created using Python as a rule-based chatbot project.")

    elif user == "where are you from":
        print("Bot: I live inside this Python program.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is machine learning":
        print("Bot: Machine Learning enables computers to learn from data.")

    elif user == "what is python":
        print("Bot: Python is an easy and powerful programming language.")

    elif user == "html":
        print("Bot: HTML is used to create web pages.")

    elif user == "css":
        print("Bot: CSS is used to style web pages.")

    elif user == "javascript":
        print("Bot: JavaScript makes web pages interactive.")

    elif user == "java":
        print("Bot: Java is an object-oriented programming language.")

    elif user == "c":
        print("Bot: C is a procedural programming language.")

    elif user == "c++":
        print("Bot: C++ supports object-oriented programming.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "thanks":
        print("Bot: Happy to help!")

    elif user == "help":
        print("\nAvailable Commands:")
        print("- hello")
        print("- hi")
        print("- hey")
        print("- good morning")
        print("- good afternoon")
        print("- good evening")
        print("- how are you")
        print("- what is your name")
        print("- who created you")
        print("- where are you from")
        print("- what can you do")
        print("- what is ai")
        print("- what is machine learning")
        print("- what is python")
        print("- html")
        print("- css")
        print("- javascript")
        print("- java")
        print("- c")
        print("- c++")
        print("- thanks")
        print("- thank you")
        print("- bye\n")

    elif user == "bye":
        print("Bot: Thank you for chatting with me.")
        print("Bot: Have a wonderful day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Type 'help' to see the available commands.\n")