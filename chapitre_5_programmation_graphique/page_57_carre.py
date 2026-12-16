# Livre « Programmation dès 9 ans ! » - page 57 : dessiner un carré

import turtle          # la boîte à outils du dessin

t = turtle.Turtle()    # crée la tortue

for i in range(4):     # répéter 4 fois
    t.forward(100)     # avance de 100 pas
    t.right(90)        # tourne de 90 degrés

turtle.done()          # garde la fenêtre ouverte
