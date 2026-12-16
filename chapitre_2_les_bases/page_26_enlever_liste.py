# Livre « Programmation dès 9 ans ! » - page 26 : chercher et enlever un élément

fruits = ["pomme", "banane", "fraise"]    # notre étagère
if "pomme" in fruits:                     # y a-t-il une pomme ?
    print("Il reste des pommes !")        # oui : on le dit
fruits.remove("fraise")                   # on enlève la fraise
print(fruits)                             # on affiche l'étagère
