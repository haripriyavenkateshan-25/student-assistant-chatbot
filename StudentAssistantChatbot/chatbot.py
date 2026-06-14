import json

# Load responses from JSON file
with open("responses.json", "r") as file:
    responses = json.load(file)

print("=" * 40)
print("Student Assistant Chatbot")
print("Type 'bye' to exit")
print("=" * 40)

while True:

    user_input = input("You: ").lower()

    found = False

    for keyword in responses:

        if keyword in user_input:

            print("Bot:", responses[keyword])

            found = True

            if keyword == "bye":
                exit()

            break

    if not found:
        print("Bot: Sorry, I don't understand.")