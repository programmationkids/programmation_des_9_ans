# Livre « Programmation dès 9 ans ! » - page 87-90 : Projet 3 : jeu Snake

import turtle                                    # l'outil pour dessiner
import time                                      # l'outil pour gérer le temps
import random                                    # l'outil pour le hasard

# 1. CRÉER LA FENÊTRE ET LES MURS
fenetre = turtle.Screen()                        # on ouvre la fenêtre du jeu
fenetre.title("Snake amélioré")                  # le titre de la fenêtre
fenetre.bgcolor("black")                         # le fond devient noir
fenetre.setup(width=600, height=600)             # taille : 600 x 600
fenetre.tracer(0)                                # on dessine tout d'un coup

mur = turtle.Turtle()                            # un stylo pour les murs
mur.hideturtle()                                 # on cache la tortue
mur.speed(0)                                     # vitesse maximum
mur.color("orange")                              # les murs sont orange
mur.pensize(4)                                   # trait épais
mur.penup()                                      # on lève le stylo
mur.goto(-280, -280)                             # on va dans le coin
mur.pendown()                                    # on pose le stylo
for _ in range(4):                               # on répète 4 fois :
    mur.forward(560)                             #   on trace un côté
    mur.left(90)                                 #   on tourne à gauche

# 2. CRÉER LE SERPENT
serpent = turtle.Turtle()                        # la tête du serpent
serpent.speed(0)                                 # vitesse maximum
serpent.shape("square")                          # forme : un carré
serpent.color("green")                           # couleur : vert
serpent.penup()                                  # il ne dessine pas
serpent.goto(0, 0)                               # il part du centre
serpent.direction = "stop"                       # au début, il ne bouge pas
corps = []                                       # la liste des morceaux du corps

# 3. CRÉER LA NOURRITURE
nourriture = turtle.Turtle()                     # la nourriture
nourriture.speed(0)                              # vitesse maximum
nourriture.shape("circle")                       # forme : un rond
nourriture.color("red")                          # couleur : rouge
nourriture.penup()                               # elle ne dessine pas
nourriture.goto(0, 100)                          # sa première place

# 4. SCORE ET MESSAGES
score = 0                                        # le score commence à 0
meilleur_score = 0                               # le meilleur score aussi
partie_terminee = False                          # la partie n'est pas finie

stylo_score = turtle.Turtle()                    # un stylo pour le score
stylo_score.hideturtle()                         # on le cache
stylo_score.penup()                              # il ne trace pas de ligne
stylo_score.color("white")                       # il écrit en blanc
stylo_score.goto(0, 250)                         # en haut de l'écran

stylo_message = turtle.Turtle()                  # un stylo pour les messages
stylo_message.hideturtle()                       # on le cache
stylo_message.penup()                            # il ne trace pas de ligne
stylo_message.color("yellow")                    # il écrit en jaune
stylo_message.goto(0, -25)                       # au milieu de l'écran

def afficher_score():                            # écrire le score :
    stylo_score.clear()                          #   on efface l'ancien
    stylo_score.write(                           #   on écrit le nouveau
        f"Score : {score}   Meilleur score : {meilleur_score}",  # le texte
        align="center", font=("Arial", 16, "bold"))  # centré, en gras

def afficher_message(texte):                     # écrire un message :
    stylo_message.clear()                        #   on efface l'ancien
    stylo_message.write(texte, align="center",   #   on écrit le texte
                        font=("Arial", 18, "bold"))  # taille 18, gras

def terminer_partie(raison):                     # quand on perd :
    global partie_terminee, meilleur_score       #   on change ces variables
    partie_terminee = True                       #   la partie est finie
    serpent.direction = "stop"                   #   le serpent s'arrête
    meilleur_score = max(meilleur_score, score)  #   on garde le record
    afficher_score()                             #   on montre le score
    afficher_message(                            #   et un message :
        raison + "  Appuie sur ESPACE pour rejouer.")  # pourquoi + rejouer

def recommencer():                               # pour rejouer :
    global score, partie_terminee                #   on change ces variables
    for morceau in corps:                        #   pour chaque morceau :
        morceau.goto(1000, 1000)                 #     on le cache loin
    corps.clear()                                #   on vide la liste
    serpent.goto(0, 0)                           #   retour au centre
    serpent.direction = "stop"                   #   le serpent s'arrête
    nourriture.goto(0, 100)                      #   la nourriture revient
    score = 0                                    #   score remis à 0
    partie_terminee = False                      #   la partie reprend
    stylo_message.clear()                        #   on efface le message
    afficher_score()                             #   on montre le score

# 5. CONTRÔLER LE SERPENT
def aller_haut():                                # flèche du haut :
    if not partie_terminee and serpent.direction != "bas":  # pas de demi-tour
        serpent.direction = "haut"               #   il monte

def aller_bas():                                 # flèche du bas :
    if not partie_terminee and serpent.direction != "haut":  # pas de demi-tour
        serpent.direction = "bas"                #   il descend

def aller_gauche():                              # flèche de gauche :
    if not partie_terminee and serpent.direction != "droite":  # pas de demi-tour
        serpent.direction = "gauche"             #   il va à gauche

def aller_droite():                              # flèche de droite :
    if not partie_terminee and serpent.direction != "gauche":  # pas de demi-tour
        serpent.direction = "droite"             #   il va à droite

def mouvement():                                 # faire avancer le serpent :
    if serpent.direction == "haut":              #   s'il va en haut,
        serpent.sety(serpent.ycor() + 20)        #   il monte de 20
    elif serpent.direction == "bas":             #   s'il va en bas,
        serpent.sety(serpent.ycor() - 20)        #   il descend de 20
    elif serpent.direction == "gauche":          #   s'il va à gauche,
        serpent.setx(serpent.xcor() - 20)        #   il recule de 20
    elif serpent.direction == "droite":          #   s'il va à droite,
        serpent.setx(serpent.xcor() + 20)        #   il avance de 20

fenetre.listen()                                 # la fenêtre écoute le clavier
fenetre.onkey(aller_haut, "Up")                  # flèche ↑ = monter
fenetre.onkey(aller_bas, "Down")                 # flèche ↓ = descendre
fenetre.onkey(aller_gauche, "Left")              # flèche ← = gauche
fenetre.onkey(aller_droite, "Right")             # flèche → = droite
fenetre.onkey(recommencer, "space")              # ESPACE = rejouer

# 6. BOUCLE PRINCIPALE DU JEU
afficher_score()                                 # on montre le score
afficher_message("Attrape la boule rouge !")     # et la consigne

while True:                                      # on répète sans arrêt :
    fenetre.update()                             #   on redessine l'écran
    if not partie_terminee:                      #   si on joue encore :
        for index in range(len(corps) - 1, 0, -1):  # de la queue vers la tête
            corps[index].goto(corps[index - 1].xcor(),  # chaque morceau va
                              corps[index - 1].ycor())  # à la place du suivant
        if len(corps) > 0:                       #   s'il y a un corps,
            corps[0].goto(serpent.xcor(), serpent.ycor())  # il suit la tête
        mouvement()                              #   la tête avance
        if serpent.distance(nourriture) < 20:    #   s'il touche la nourriture :
            nourriture.goto(random.randrange(-240, 241, 20),  # nouvelle place
                            random.randrange(-240, 241, 20))  # au hasard
            nouveau_morceau = turtle.Turtle()    #     un nouveau morceau
            nouveau_morceau.speed(0)             #     vitesse maximum
            nouveau_morceau.shape("square")      #     forme : un carré
            nouveau_morceau.color("lightgreen")  #     couleur : vert clair
            nouveau_morceau.penup()              #     il ne dessine pas
            corps.append(nouveau_morceau)        #     on l'ajoute au corps
            score += 10                          #     +10 points
            meilleur_score = max(meilleur_score, score)  # on garde le record
            afficher_score()                     #     on montre le score
            afficher_message(                    #     et un message :
                "Bravo ! Le serpent grandit : +10 points")  # bravo !
        if (serpent.xcor() >= 280 or serpent.xcor() <= -280  # s'il sort à gauche/droite
                or serpent.ycor() >= 280 or serpent.ycor() <= -280):  # ou en haut/bas
            terminer_partie("Mur touché ! Partie terminée.")  # perdu !
        for morceau in corps:                    #   pour chaque morceau :
            if serpent.distance(morceau) < 15:   #     si la tête le touche,
                terminer_partie(                 #     c'est perdu :
                    "Tu as touché le serpent ! Partie terminée.")  # message
                break                            #     on arrête de vérifier
    time.sleep(0.1)                              # petite pause : jeu jouable
