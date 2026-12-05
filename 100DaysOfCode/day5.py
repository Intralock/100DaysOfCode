while True:
    print("Hey! Ask me a question to see which Marvel superhero you are:")

    spiderman = input("Do you like hanging out (if you get my drift!)")
    if spiderman.lower() == "yes":
        print("Aha! You are Spiderman")
        continue
    else:
        print("Hmm, guess you're not Spiderman")

    iron_man = input("Do you like flying in your multi-million dollar suits?")
    if iron_man.lower() == "yes":
        print("Ok, your Iron Man")
        continue
    else:
        print("You're not Iron Man either")

    thor = input("Do you like lightning?")
    if thor.lower() == "yes":
        print("You're Thor!")
        continue
    else:
        print("Strange, you're not Thor")

    black_panther = input("Would you class yourself as someone who is clever yet highly skilled?")
    if black_panther.lower() == "yes":
        print("You're Black Panther! WAKANDA FOREVER")
    else:
        print("I give up, I don't know who you are anymore...")