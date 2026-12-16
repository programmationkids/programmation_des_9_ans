# Livre « Programmation dès 9 ans ! » - page 51 : duel de dés

import random                              # la boîte du hasard

def lancer_de():                           # ma fonction dé
    return random.randint(1, 6)            # un nombre de 1 à 6

moi = lancer_de()                          # mon lancer
ami = lancer_de()                          # le lancer de l'ami
print("Toi :", moi, "- Ton ami :", ami)    # affiche les 2 dés

if moi > ami:                              # j'ai plus ?
    print("Tu gagnes !")                   # je gagne
elif moi < ami:                            # l'ami a plus ?
    print("Ton ami gagne !")               # il gagne
else:                                      # sinon
    print("Égalité !")                     # égalité
