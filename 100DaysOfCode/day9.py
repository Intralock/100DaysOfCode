print("Welcome to the Generation Identifier! Please type in the year you were born and we will tell you what generation you are classed as..")

year = int(input("What year were you born?"))
if 1883 <= year <= 1900:
    print("Lost Generation")
elif 1901 <= year <= 1927:
    print("Greatest Generation")
elif 1928 <= year <= 1945:
    print("Silent Generation")
elif 1946 <= year <= 1964:
    print("Baby Boomers")
elif 1965 <= year <= 1980:
    print("Generation X")
elif 1981 <= year <= 1996:
    print("Millenials")
elif 1997 <= year <= 2012:
    print("Generation Z")
elif 2013 <= year <= 2026:
    print("Generation Alpha")
