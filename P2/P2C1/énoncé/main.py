strnombre1 = input("entre le nombre 1 : ")
strnombre2 = input("entre le nombre 2 : ")

if not strnombre1.isnumeric() or not strnombre2.isnumeric() :
    raise SystemExit("Fin du programme")
else:
    nombre1 = int(strnombre1)
    nombre2 = int(strnombre2)

operation = input("entre un opérateur (+, -, * ou /) : ")

if operation not in ["+", "-", "*", "x", "/"] :
    raise SystemExit("Fin du programme")

resultat = 0

match operation:
    case "+":
        resultat = nombre1 + nombre2
    case "-":
        resultat = nombre1 - nombre2
    case "*":
        resultat = nombre1 * nombre2
    case "x":
        resultat = nombre1 * nombre2
    case "/":
        if nombre2 == 0:
            raise SystemExit("Fin du programme")
        resultat = round(nombre1 / nombre2, 2)
    case _:
        print("le programme ne devrait pas arriver ici !")

print(f"{nombre1} {operation} {nombre2} = {resultat}")