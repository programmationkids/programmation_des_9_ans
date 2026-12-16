# Livre « Programmation dès 9 ans ! » - page 58 : dessiner un triangle

import turtle          # la boîte à outils du dessin

t = turtle.Turtle()    # crée la tortue

for i in range(3):     # répéter 3 fois
    t.forward(100)     # avance de 100 pas
    t.right(120)       # tourne de 120 degrés

turtle.done()          # garde la fenêtre ouverte
