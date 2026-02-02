class Combat():
    
    def __init__(self,list_hero,list_ennemi):
        self.list_hero = list_hero
        self.list_ennemi = list_ennemi
        self.end = False

    def attaquer(self):
        pass

    def est_fini(self):
        return self.list_ennemi != [] 