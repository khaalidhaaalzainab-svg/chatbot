import time

def chatbot():
    print("Chatbot: Hello! I'm your Python assistant. What's your name?")
    user_name = input("You: ")
    
    print(f"Chatbot: Nice to meet you, {user_name}! How can I help you today?")
    
    while True:
        # Get user input and convert to lowercase for easier matching
        user_input = input(f"{user_name}: ").lower()

        # Logic for responses
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hey there! Hope you're having a great day.")
        
        elif "how are you" in user_input:
            print("Chatbot: I'm just a collection of code, but I'm functioning perfectly! How about you?")
            
        elif "time" in user_input:
            current_time = time.strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {current_time}.")
            
        elif "python" in user_input:
            print("Chatbot: Python is my favorite language! It's great for building AI.")

        elif "bye" in user_input or "exit" in user_input:
            print(f"Chatbot: Goodbye, {user_name}! Have a wonderful day.")
            break # This exits the loop and ends the program
            
        else:
            print("Chatbot: I'm not sure I understand that yet. Can you try asking something else?")

if __name__ == "__main__":
    chatbot()