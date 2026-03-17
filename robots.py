robots = ["atlas" , "spot" , "optimus" , "wall-e"]

def defier(liste, gagnant):
    liste.append(gagnant)
    for robot in liste:
        print(robot)
gagnant = input("Quel robot a gagné?")

defier(robots, gagnant)

if len(robots) >= 5:
    print("tournoi complet !")
else:
    print("Il manque encore des robots")