print("=== Positivity Machine ===")

name = str(input("Hello! What's your name?"))
achievement = str(input(f"Hello {name}! So, what do you want to achieve within the next year?"))
print(f"It's good to see that you want to {achievement}. Remember, don't give up and block out the haters, okay?")

positivity = int(input("Out of 10, how do you feel today?"))
if positivity <= 2:
    print("Keep your head up, things will get better, I promise")
elif positivity >= 7:
    print("Good! Let's keep this positivity up through the day")
else:
    print("Don't worry, just focus and things will improve")

