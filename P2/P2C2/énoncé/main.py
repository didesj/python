nombres = input("saisir une liste de nombres séparés par des virgules (par exemple : \"1,2,3,4\") : ")
liste = nombres.split(",")

liste_entier = []

for nombre in liste:
    nb = int(nombre)
    liste_entier.append(nb)

somme = 0
for nb in liste_entier:
    somme += nb

moyenne = somme / len(liste)

nb_sup_moy_count = 0
for nb in liste_entier:
    if nb > moyenne:
        nb_sup_moy_count += 1

print(f"Somme = {somme}")
print(f"Moyenne = {moyenne}")
print(f"Nombre de nombres superieur à la moyenne {moyenne} = {nb_sup_moy_count}")