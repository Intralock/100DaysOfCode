f1 = str(input("Do you like watching F1?"))
if f1 == "Yes":
    print("Ok, cool cool")
else:
    print("Don't talk to me")
faveDriver = str(input("Ok, if you like F1, who is your favorite driver"))
if faveDriver == "Lewis Hamilton":
    print("THE GOAT!!!")
elif faveDriver == "Lando Norris":
    print("Average fanboy...")
elif faveDriver == "Arvid Lindblad":
    print("He's decent, very good rookie")
else:
    print("Hmm okay...")
faveTrack = str(input("What is the best track in your opinion?"))
if faveTrack == "Silverstone":
    print("Good choice!")
elif faveTrack == "Monza":
    print("Ok, not too bad, very fast flowing track, overall it is decent")
else:
    print("Nope, not the best track")
faveTeam = str(input("Ok, last question: Who is your favorite team?"))
if faveTeam == "Mercedes":
    print("Good choice")
elif faveTeam == "Red Bull":
    print("Interesting")
elif faveTeam == "McLaren":
    print("Not suprising")
elif faveTeam == "Ferrari":
    print("Adding that to the words of wisdom")
else:
    print("Strange, but ok we'll go with it.")