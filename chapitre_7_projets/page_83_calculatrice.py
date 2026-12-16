# Livre « Programmation dès 9 ans ! » - page 83 : Projet 2 : calculatrice simple

def addition(a, b):                                             # fonction +
    return a + b                                                # renvoie la somme
def soustraction(a, b):                                         # fonction -
    return a - b                                                # renvoie la différence
def multiplication(a, b):                                       # fonction *
    return a * b                                                # renvoie le produit
def division(a, b):                                             # fonction /
    if b != 0:                                                  # pas de division par 0
        return a / b                                            # renvoie le quotient
    else:                                                       # sinon
        return "Erreur : division par zéro !"                   # message d'erreur

print("Bonjour ! Bienvenue dans la calculatrice !")             # dit bonjour
operation = input("Choisis une opération (+, -, * ou /) : ")    # le symbole
nombre1 = float(input("Premier nombre : "))                     # 1er nombre
nombre2 = float(input("Deuxième nombre : "))                    # 2e nombre

if operation == "+":                                            # addition ?
    print("Résultat :", addition(nombre1, nombre2))             # affiche
elif operation == "-":                                          # soustraction ?
    print("Résultat :", soustraction(nombre1, nombre2))         # affiche
elif operation == "*":                                          # multiplication ?
    print("Résultat :", multiplication(nombre1, nombre2))       # affiche
elif operation == "/":                                          # division ?
    print("Résultat :", division(nombre1, nombre2))             # affiche
else:                                                           # symbole inconnu
    print("Tape +, -, * ou /")                                  # rappelle les choix
