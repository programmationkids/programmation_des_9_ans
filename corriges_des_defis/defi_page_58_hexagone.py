# Livre « Programmation dès 9 ans ! » - page 96 : corrigé du défi de la page 58

import turtle          # la boîte à outils du dessin

t = turtle.Turtle()    # crée la tortue

for i in range(6):     # 6 côtés
    t.forward(100)     # avance de 100 pas
    t.right(60)        # 360 ÷ 6 = 60

turtle.done()          # garde la fenêtre ouverte
