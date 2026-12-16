# Livre « Programmation dès 9 ans ! » - page 96 : corrigé du défi de la page 51

import random                        # la boîte du hasard

def lancer_de_geant():               # mon dé géant
    return random.randint(1, 100)    # entre 1 et 100

print(lancer_de_geant())             # un nombre au hasard
