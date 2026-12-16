# Livre « Programmation dès 9 ans ! » - page 37 : la tirelire

argent = 0                                # la tirelire est vide
semaines = 0                              # 0 semaine au début
while argent < 20:                        # pas encore 20 € ?
    argent += 3                           # on ajoute 3 €
    semaines += 1                         # une semaine de plus
print("Il faut", semaines, "semaines")    # on affiche le résultat
