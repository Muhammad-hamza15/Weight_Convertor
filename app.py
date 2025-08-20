print("Opposite Weight converter")
print("__________________________")
print("")
print("This convorter will convert your weight from lbs to kg and kg to lbs")
user_weight= int(input("Enter your weight: "))
weight = input("Is your weight in L(pounds) or K(kilograms)?").upper()


if weight == "L":
     converter  = user_weight * 0.45
     print(f"You are {converter} kilos")
elif weight == "K" :
     converter =   user_weight / 0.45
     print(f"You are {converter} lbs")
else:
     print("Invalid input")