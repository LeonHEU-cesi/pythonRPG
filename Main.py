from Personnage import Hero
from Arme import Epee
from Armure import Bouclier

point_degat = 10
point_armure = 5
vie_max = 10
bouclier = Bouclier(2,10)
arme = Epee(2,1)
nom = "Léon"
velo= 40

mon_perso = Hero(point_degat,point_armure,vie_max,velo,nom,bouclier,None)

mon_perso.actu_equipement()

print(mon_perso)
