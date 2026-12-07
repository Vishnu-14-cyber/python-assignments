while True:
    user_input = input("Enter your input: ").lower()
    # 1. If input is bye
    if user_input == "bye":
        print("Bye")
        break
    # 2. If input is library
    elif user_input == "library":
        print("Bot: The library is open 8:30 AM to 6 PM, Monday to Saturday.")
    # 3. If input is bus
    elif user_input == "bus":
        print("Bot: Apply for a bus pass at the transport office.")
    # 4. For other inputs
    else:
        print("Bot: I do not know. Please contact the office.")