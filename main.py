# -------------------
#
#   Date : 2025-01-21
#   Auteur : Lodjo28
#   Nom du fichier : main
#   Version : 0.1
#
# -------------------

matrice = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]

win = False
x_tour = True
while not win:
    x = int(input("Donner un x : "))
    y = int(input("Donner un y : "))

    if x_tour:
        matrice[x][y] = "X"
    else:
        matrice[x][y] = "O"
    
    x_tour = not x_tour
            
        







    for i in matrice:
        print(i)
    print("---------")