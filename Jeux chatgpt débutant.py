# Demande le prénom et l'âge de l'utilisateur
# Affiche : "Bonjour [prénom], tu as [âge] ans"
# Si l'âge >= 18 → "Tu es majeur"
# Sinon → "Tu es mineur"
# Répète l’affichage 3 fois avec une boucle for

for i in range(3):
    print("Bonjour, comment t'appelles-tu ?")
    name = input()

    print("Quel âge as-tu ?")
    age = int(input())

    print(f"Bonjour {name}, tu as {age} ans")

    if age >= 18:
        print("Tu es majeur")
    else:
        print("Tu es mineur")

