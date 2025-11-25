from random import uniform
print(" ")
print("On va jouer à un jeux")
print("Je vais choisir un nombre entre 0 et 1000")
print("Et tu vas deviner le nombre auquel je pense, tu as 10 essais")

y = int(uniform(0,1000))

for i in range (10):
    x = int(input())

    if x > y:
        print("Trop grand")

    elif x == y:
        print("Tu as réussis !")

    else:
        print ("Trop petit")