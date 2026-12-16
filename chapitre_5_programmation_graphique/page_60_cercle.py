# Livre « Programmation dès 9 ans ! » - page 60 : dessiner un cercle

import turtle          # la boîte à outils du dessin

t = turtle.Turtle()    # crée la tortue

for i in range(36):    # répéter 36 fois
    t.forward(20)      # avance de 20 pas
    t.right(10)        # tourne de 10 degrés

turtle.done()          # garde la fenêtre ouverte
