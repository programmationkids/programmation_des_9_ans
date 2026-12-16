# Livre « Programmation dès 9 ans ! » - page 52 : mini-projet : ton nom de super-héros

import random                                                   # la boîte du hasard

debuts = ["Captain", "Super", "Méga", "Ultra"]                  # 1res parties
fins = ["Python", "Éclair", "Pixel", "Fusée"]                   # 2es parties

def nom_de_heros():                                             # ma fonction
    return random.choice(debuts) + " " + random.choice(fins)    # colle 2 mots

print("Ton nom de super-héros :", nom_de_heros())               # affiche le nom
