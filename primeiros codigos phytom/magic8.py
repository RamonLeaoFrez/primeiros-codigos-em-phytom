import random
def magic_8_ball():
    responses = [
        "Yes, definitely.",
        "Ask again later.",
        "Don't count on it.",
        "It is certain.",
        "My sources say no.",
        "Outlook not so good.",
        "Yes, in due time.",
        "You may rely on it.",
        "As I see it, yes.",
        "Better not tell you now.",
        "Cannot predict now.",
        "Concentrate and ask again.",
        "Very doubtful.",
        "Yes, definitely not.",
        "It is decidedly so.",
        "Most likely.",
        "Outlook good.",
        "Yes.",
    ]
    random_response = random.choice(responses)
    return random_response
print("Welcome to the Magic 8 Ball!")
question = input("What is your question?")
print("Magic 8 Ball says:", magic_8_ball())