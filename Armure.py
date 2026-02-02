class Armure():

    def __init__(self,defense):
        self.__defense = defense
    
    def get_defense(self):
        return self.__defense

class Bouclier(Armure):
    def __init__(self, defense,dura):
        super().__init__(defense)
        self.__dura = dura
    def get_dura(self):
        return self.__dura
    