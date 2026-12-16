# Livre « Programmation dès 9 ans ! » - page 49 : bonus : le cri de toute ton équipe

def cri_de_heros(nom):                               # reçoit un nom
    print("Attention, voici " + nom + " !")          # annonce le héros
    print("Le code est mon super-pouvoir !")         # sa devise
    print("En avant !")                              # son cri

cri_de_heros("Super Léa")                            # appel pour Léa

equipe = ["Super Léa", "Captain Tom", "Méga Zoé"]    # 3 héros
for heros in equipe:                                 # pour chaque héros
    cri_de_heros(heros)                              # lance son cri
