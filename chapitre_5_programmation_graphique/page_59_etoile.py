# Livre « Programmation dès 9 ans ! » - page 59 : dessiner une étoile

import turtle          # la boîte à outils du dessin

t = turtle.Turtle()    # crée la tortue

for i in range(5):     # répéter 5 fois
    t.forward(150)     # avance de 150 pas
    t.right(144)       # tourne de 144 degrés

turtle.done()          # garde la fenêtre ouverte
