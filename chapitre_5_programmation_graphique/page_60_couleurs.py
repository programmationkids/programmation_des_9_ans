# Livre « Programmation dès 9 ans ! » - page 60 : les couleurs

import turtle                                                      # la boîte à outils du dessin

t = turtle.Turtle()                                                # crée la tortue
colors = ["red", "blue", "green", "orange", "purple", "yellow"]    # 6 couleurs

for i in range(36):                                                # 36 petits pas
    t.color(colors[i % len(colors)])                               # couleur suivante
    t.forward(20)                                                  # avance de 20 pas
    t.right(10)                                                    # tourne de 10 degrés

turtle.done()                                                      # garde la fenêtre ouverte
