# Livre « Programmation dès 9 ans ! » - page 81-82 : Projet 1 : jeu de devinettes

import random                                                         # la boîte du hasard

nombre_secret = random.randint(1, 100)                                # nombre secret
tentatives = 0                                                        # compteur d'essais
trouve = False                                                        # pas encore trouvé

print("Je pense à un nombre entre 1 et 100. Essaie de deviner !")     # règle du jeu

while not trouve:                                                     # tant que pas trouvé
    devine = int(input("Devine le nombre : "))                        # le joueur propose
    tentatives += 1                                                   # un essai de plus
    if devine == nombre_secret:                                       # c'est le bon ?
        print(f"Bravo ! Tu as trouvé en {tentatives} tentatives.")    # bravo
        trouve = True                                                 # on arrête la boucle
    elif devine < nombre_secret:                                      # trop petit ?
        print("C'est plus grand.")                                    # indice
    else:                                                             # sinon trop grand
        print("C'est plus petit.")                                    # indice
