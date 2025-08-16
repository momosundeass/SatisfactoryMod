from Lib import mod
from Lib import jsonGen
from Lib.item import Item 

class Schematic:
    def __init__(self, id, typeUnlock = None):
        self.__dict__["$schema"] = "https://raw.githubusercontent.com/budak7273/ContentLib_Documentation/main/JsonSchemas/CL_Schematic.json"
        self.ID = "Schematic_" + id
        self.isPatch = False
        self.Name = id
        if typeUnlock is not None:
            self.Type = typeUnlock

    def PatchAt(self, assetPath:str):
        self.isPatch = True
        self.patch = assetPath
        return self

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
    
    def Cost(self, costs, patch = None):
        if patch is not None:
            self.ClearCost = patch
            self.isPatch = True
        
        if type(costs) != list:
            self.Cost = [costs]
            return self

        self.Cost = costs
        return self

    def Coupon(self, category:str, subCategory:str, amount:int):
        self.Cost = [Item("ResourceSinkCoupon", amount)]
        self.Category = category
        self.SubCategories = [subCategory]
        return self
    def Order(self, order:int):
        self.MenuPriority = order
        return self
    def InvSlot(self, amount:int):
        self.InventorySlotsToGive = amount
        return self

    def Visual(self, vk:str):
        self.VisualKit = vk
        return self

    def ToJson(self):
        if "Cost" in self.__dict__:
            RawCost = []
            for c in self.Cost:
                RawCost.append(c.ToJson())
            self.Cost = RawCost
        return self.__dict__

    def Done(self):
        directory = "../ContentLib/Schematics/Gen/"
        if self.isPatch:
            directory = "../ContentLib/SchematicPatches/Gen/"
            self.__dict__.pop("Name")
        
        jsonGen.ToJson(self, directory + mod.GetModDir() + self.ID + ".json")
