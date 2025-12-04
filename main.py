def decide(answer):
    if answer == "yes":
        return "Shutting down..."
    elif answer == "no":
        return "Shutdown aborted."
    else:
        return "Sorry, I don't understand."

user_input = input("Shut down? yes or no: ")
print(decide(user_input))
