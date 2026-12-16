# Livre « Programmation dès 9 ans ! » - page 70-71 : une IA qui reconnaît les desserts
# Il faut d’abord installer scikit-learn, avec un adulte : pip install scikit-learn

from sklearn.tree import DecisionTreeClassifier                     # l'arbre de décision

donnees = [                                                         # [sucré, chaud]
    [1, 0],                                                         # Glace
    [0, 1],                                                         # Épinards
    [1, 1],                                                         # Crêpe
    [0, 0]                                                          # Salade
]                                                                   # fin des exemples
resultats = ["dessert", "pas dessert", "dessert", "pas dessert"]    # les réponses

ia = DecisionTreeClassifier()                                       # crée l'IA
ia.fit(donnees, resultats)                                          # l'IA apprend

print("Teste ton aliment avec l'IA !")                              # message d'accueil
sucre = int(input("Est-il sucré ? (1 = oui, 0 = non) : "))          # 1re question
chaud = int(input("Est-il chaud ? (1 = oui, 0 = non) : "))          # 2e question

prediction = ia.predict([[sucre, chaud]])                           # l'IA devine
print("L'IA pense que ton aliment est :", prediction[0])            # sa réponse
