# Class mère Personnage
class Personnage():
    
    def __init__(self,point_degat,point_armure,vie_max,velo,nom):
        self.__vie_max = vie_max
        self.__vie = vie_max
        self.__point_armure = point_armure
        self.__point_degat = point_degat
        self.velo = velo
        self.__nom = nom

    def get_vie(self):
        return self.__vie
    
    def get_vie_max(self):
        return self.__vie_max
    
    def set_perd_vie(self,dgt):
        self.__vie -= (dgt-self.__point_armure) 

    def get_nom(self):
        return self.__nom
    
    def get_point_armure(self):
        return self.__point_armure
    
    def set_point_armure(self,armure_def):
        
        self.__point_armure += armure_def
    
    def get_point_degat(self):
        return self.__point_degat
    
    def set_point_degat(self,arme_dgt):
        self.__point_degat += arme_dgt


    def barre_de_vie(self):
        BD_vie = ""
        for i in range(self.__vie):
            BD_vie += "🟩"
        for i in range(self.__vie_max - self.__vie):
            BD_vie +="🟥"
        return BD_vie
    
    def prend_dgt(self,dgt):
        if (dgt-self.get_point_armure()>0):
            self.set_perd_vie(dgt)
            print("Prend ", dgt-self.get_point_armure()," dégats")
        else:
            print("Sans effet")
        


# Mon perso principale
class Hero(Personnage):

    def __init__(self,point_degat,point_armure,vie_max,velo,nom,bouclier,arme):
        super().__init__(point_degat,point_armure,vie_max,velo,nom)
        self.__bouclier = bouclier
        self.__arme = arme

    def __str__(self):
        return f"{self.get_nom()} : {self.barre_de_vie()}"    
    
    def actu_equipement(self):
        if(self.__bouclier == None):
            print("Pas de bouclier")
        elif(self.__bouclier.get_dura() <= 0):
            print("Plus de durabilité")
        else:
            self.set_point_armure(self.__bouclier.get_defense())
            
        if(self.__arme == None):
            print("Pas d'arme")            
        else:
            self.set_point_degat(self.__arme.get_degats())

    # def prend_dgt(self,arme):
    #     if(self.__bouclier.get_dura()>0):
    #         self.__bouclier.set_dura(self.__bouclier.get_dura-arme.get_prec())
    #     else:
    #         self.__bouclier = None
        


# Les méchants
class Ennemi(Personnage):

    def __init__(self, point_degat, point_armure,vie_max,velo,nom):
        super().__init__(point_degat, point_armure,vie_max,velo,nom)

    
    def __str__(self):
        return f"{self.get_nom()} ({self.barre_de_vie()})"
    
    

