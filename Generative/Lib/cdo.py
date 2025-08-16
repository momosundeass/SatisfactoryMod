from Lib import jsonGen
from Lib import mod

class CDO:
    def __init__(self, id, cls:str):
        self.isPatch = False
        self.Class = cls
        self.ID = id
    
    def Edit(self, property, value):
        if "Edits" not in self.__dict__:
            self.Edits = []
        self.Edits.append({"Property":property, "Value":value})
        return self
    
    def Category(self, category:str):
        return self.Edit("mCategory", category)

    def ToJson(self):
        return self.__dict__
    
    def Done(self):
        directory = "../ContentLib/CDOs/Gen/"
        jsonGen.ToJson(self, directory + mod.GetModDir() + self.ID + ".json")