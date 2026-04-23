#Ce code est en .py. Recopiez-là sur Notepad et enregistrez-là sur programme.py.
from turtle import *
def contrôleur(quoi, val):
    quoi = quoi.upper()
    if quoi == "F":
        forward(val)
    elif quoi == "B":
        backward(val)
    elif quoi == "R":
        right(val)
    elif quoi == "L":
        left(val)
    elif quoi == "U":
        penup()
    elif quoi == "D":
        pendown()
    elif quoi == "N":
        reset()
    else:
        print("Commande inconnue")
def découpeur(commandes):
    liste_cmd = commandes.split('-')
    for cmd in liste_cmd:
        long_cmd = len(cmd)
        if long_cmd == 0:
            continue
        type_cmd = cmd[0]
        num = 0
        if long_cmd > 1:
            num_chaîne = cmd[1:]
            num = int(num_chaîne)
        print(cmd, ':', type_cmd, num)
        contrôleur(type_cmd, num)
instructions = '''Tape tes commandes de déplacement de la tortue :
par ex. F100-R45-U-F100-L45-D-F100-R90-B50

N = Nouvel dessin
U/D = Lever/Poser le stylo
F100 = Avancer de 100
B50 = Reculer de 50
R90 = Tourner à droite de 90 degrés
L45 = Tourner à gauche de 45 degrés
END = Fin du programme'''
screen = getscreen()
while True:
    commandes_t = screen.textinput('Machine à dessiner', instructions)
    print(commandes_t)
    if commandes_t == None or commandes_t.upper() == 'END':
        break

    découpeur(commandes_t)
