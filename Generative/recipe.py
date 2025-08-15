from machine import Machine
from schematic import Schematic
import mod
import jsonGen

class Recipe:
    def __init__(self, id):
        self.__dict__["$schema"] = "https://raw.githubusercontent.com/budak7273/ContentLib_Documentation/main/JsonSchemas/CL_Recipe.json"
        self.ID = "Recipe_" + id
        self.isPatch = False
        self.Name = id

    def SetName(self, name):
        self.Name = name
        return self

    def Category(self, category):
        self.OverrideCategory = category
        return self
    
    def Ingredients(self, items, patch=None):
        if patch is not None:
            self.ClearIngredients = patch
            isPatch = True
        
        if type(items) != list:
            self.Ingredients = [items]
            return self
        self.Ingredients = items
        return self
    
    def Products(self, items, patch=None):
        if patch is not None:
            self.ClearProducts = patch
            isPatch = True
        
        if type(items) != list:
            self.Products = [items]
            return self
        self.Products = items
        return self
    
    def Time(self, timeInSec):
        self.ManufacturingDuration = timeInSec
        return self

    def In(self, machine):
        if type(machine) == Machine:
            self.ProducedIn = [machine.value]
        else:
            self.ProducedIn = [machine]
        return self

    def Unlock(self, schematic:str):
        self.UnlockedBy = [schematic]
        return self

    def PatchAt(self, content:str):
        self.isPatch = True 
        self.patch = content
        return self

    def Alternate(self, dependOn):
        self.Alternate = Schematic(self.ID, "Alternate").Depend(dependOn).SetName(self.Name).Recipe(self.ID)
        return self

    def ToJson(self):
        if "Ingredients" in self.__dict__:
            RawIngredients = []
            for i in self.Ingredients:
                RawIngredients.append(i.ToJson())
            self.Ingredients = RawIngredients
        if "Products" in self.__dict__:
            RawProducts = []
            for i in self.Products:
                RawProducts.append(i.ToJson())
            self.Products = RawProducts
        return self.__dict__

    def Done(self):
        directory = "../ContentLib/Recipes/Gen/"
        if self.isPatch:
            directory = "../ContentLib/RecipePatches/Gen/"
            self.__dict__.pop("Name")
        

        if "Alternate" in self.__dict__:
            self.Alternate.Done()
            self.__dict__.pop("Alternate")
    
        jsonGen.ToJson(self, directory + mod.GetModDir() + self.ID + ".json")


    