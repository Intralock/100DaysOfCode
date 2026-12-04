import random
import time
from time import sleep

print("Hello there...")

question = input("Ask me anything")

list = ["You know, I use Linux Arch", "Sir, why did I get sent out", "Dhruv, is Mr Reddy your dad??", "You know what, Mr Bentley probably goons in his office", "Ah, it's the Goon Cave", "Mr Chambers of Secrets", "Do you want to go out?", "Henry will NEVER get a girlfriend", "BARNABEY", "Is Ms Kotecha your mum?", "I love annoying Dhruv", "You know what?", "HITESH!", "Did you want to go out to London", "I'm going to spam Google", "Go talk to your bald dad"]

answer = random.choice(list)
print(f"{answer}")

sleep(3)

print("Do you want to be fired from Fidget Fusion?")

sleep(1)
print(".")
sleep(1)
print(".")
sleep(1)
print(".")
sleep(1)
print("Jaden is hacking your bank account")
sleep(1)
print("Fight the small brown person to keep all of your money!")


jaden_health = 40
player_health = 50
jaden_d6 = [1, 2, 3, 4, 5, 6, 7]
player_d6 = [1, 2, 3, 4, 5, 6]


while jaden_health > 0 and player_health > 0:
  print("\nit's your turn to act!, submit H to hack, P to punch or T to talk")
  action = input("What do you want to do? H, P or T: ").upper()

  if action == "H":
    roll = random.choice([1, 2, 3, 4, 5, 6])
    jaden_health -= roll
    print(f"Jaden took {roll} damage from your kick! (Jaden Health: {jaden_health})")
  elif action == "P":
    roll = random.choice([1, 2, 3, 4])
    jaden_health -= roll
    print(f"Jaden took {roll} damage from your punch (Jaden Health: {jaden_health})")
  elif action == "T":
    choice = input("Insult or Compliment (I or C)? ").upper()
    if choice == "I":
      print("Jaden improved his hacking skills and powers up!")
      dhruv_d6 = [1, 2, 3, 4, 5, 6, 7, 8]
    elif choice == "C":
      print("Jaden's affection for Mr Bentley got the best of him, attack power down!")
      dhruv_d6 = [1, 2, 3, 4]
    else:
      print("Bad input, your turn has been skipped!")
  else:
    print("Bad input, your turn has been skipped!")


  if jaden_health <= 0:
    break

  sleep(1)
  print("\nJaden's turn!")
  sleep(1)

  rndm = [1, 1, 1, 1, 1, 2, 2, 2, 3]
  rip = random.choice(rndm)

  if rip == 1:
    print("Jaden has overridden your firewall!")
    roll = random.choice(jaden_d6)
    player_health -= roll
    print(f"You took {roll} damage (Your Health: {player_health})")
  elif rip == 2:
    print("Jaden has discovered your address!")
    roll = random.choice(jaden_d6)
    player_health -= roll
    print(f"You took {roll} damage! (Your Health: {player_health})")
  elif rip == 3:
    print("Jaden tried to talk to you!")
    ill = random.choice([1, 2])
    if ill == 1:
      print("Jaden called you a scammer and that you belong in Dharavi! Attack power down!")
      player_d6 = [1, 2, 3, 4]
    else:
      print("Jaden complimented you! Attack power up!")
      player_d6 = [3, 4, 5, 6, 7, 8]


if jaden_health <= 0:
  sleep(1)
  print("\nYou defeated Jaden!")
  sleep(1)
  print("WHAT! YOU BEAT ME? Fair enough, at least I'm still better than Dhruv")
  print("Jaden: *Dies*")
  sleep(1)
  print("You got the hacker ending! Shortly after this the police track you down and capture you and put you in a maximum security prison. You stay there for the rest of your life...")
else:
  sleep(1)
  print("\nYour health fell to 0!, Dhruv has defeated you")
  sleep(1)
  print("Jaden: Yeah, thats what you get for challenging me!")
  print("You lose all your money and die of pnuemonia on the streets!")
  print("Sequel coming soon!")