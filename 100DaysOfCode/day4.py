from xmlrpc.client import boolean
# Create a story based off on inputs

print("===The Adventure Simulator===")
print("You will be asked a series of questions that determine your story...")
name = str(input("What is your name?"))
enemy = str(input("Who do you want to be your enemy"))
hero = str(input("Are you a hero or a villain?"))
superpower = str(input("If you could choose a superpower, what would it be?"))
job = str(input("If could choose any job, what would it be?"))

print("Ok, are you ready...")
print(f"""Once upon a time, there was a {job} called {name}. 
He was an ordinary fellow and asked for nothing from no-one.
However, little did anyone know, he was a {hero}, who had the powers of {superpower}
His arch nemisis was called {enemy}.
They are very, very nasty as they destroyed the towers of Krypton and blew up Elias' house with a molotov cocktail.""")