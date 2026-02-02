class Arme():

    def __init__(self,degats,perc):
        self.__degats = degats
        self.__perc = perc        

    def get_degats(self):
        return self.__degats
    
    def get_perc(self):
        return self.__perc

class Epee(Arme):
    def __init__(self, degats,perc):
        super().__init__(degats,perc)


class Marteau(Arme):
    def __init__(self, degats,perc):
        super().__init__(degats,perc)

