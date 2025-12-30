def salaire_mensuel(salaire_annuel):
    return int(salaire_annuel) / 12

def salaire_hebdomadaire(salaire_mensuel):
    return salaire_mensuel / 4

def salaire_horaire(salaire_hebdomadaire, heures_travaillees):
    return salaire_hebdomadaire / int(heures_travaillees)

salaire_annuel_value = input("Quel est le montant votre salaire annuel ? ")
heures_travaillees_value = input("Combien d'heure travaillé vous par semaine ? ")

salaire_horaire_value = salaire_horaire(salaire_hebdomadaire(salaire_mensuel(salaire_annuel_value)), heures_travaillees_value)

print(f"Votre salaire horaire est de {round(salaire_horaire_value, 2)}")