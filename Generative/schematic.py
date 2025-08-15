import mod
import jsonGen

class Schematic:
    def __init__(self, id, typeUnlock):
        self.__dict__["$schema"] = "https://raw.githubusercontent.com/budak7273/ContentLib_Documentation/main/JsonSchemas/CL_Schematic.json"
        self.ID = "Schematic_" + id
        self.isPatch = False
        self.Name = id
        self.Type = typeUnlock

    def SetName(self, name):
        self.Name = name
        return self
    
    def Depend(self, depends):
        if type(depends) != list:
            self.DependsOn = [depends]
            return self
        self.DependsOn = depends
        return self
    
    def Recipe(self, recipes):
        if type(recipes) != list:
            self.Recipes = [recipes]
            return self
        self.Recipes = recipes
        return self
    
    def ToJson(self):
        return self.__dict__

    def Done(self):
        directory = "../ContentLib/Schematics/Gen/"
        if self.isPatch:
            directory = "../ContentLib/SchematicPatches/Gen/"
        
        jsonGen.ToJson(self, directory + mod.GetModDir() + self.ID + ".json")
