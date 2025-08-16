from Lib.recipe import Recipe
from Lib.item import Item
from Lib.machine import Machine
from Lib.mod import Mod

Mod.Target = "Farming"
Recipe("CottonGold").SetName("Copper Transformation").Category("Bio Refinement")\
    .Ingredients(Item("OreCopper", 60), Item("FF_Crop_Cotton", 50), Item("DarkEnergy", 1000))\
    .Products(Item("OreGold", 50))\
    .Time(30).In(Machine.Encoder).Unlock("Schematic_9-2_C")\
.Done()

Recipe("CottonGold2").SetName("Caterium Deposit").Category("Bio Refinement")\
    .Ingredients(Item("OreCopper", 5), Item("FF_Crop_Cotton", 9), Item("HeavyOilResidue", 1000))\
    .Products(Item("OreGold", 4))\
    .Time(6).In(Machine.Blender)\
.Alternate("Schematic_9-2_C").Done()


Crops = ["Carrot", "Corn", "Potato", "wheat"]
for c in Crops:
    Recipe("Water_" + c).PatchAt(f"/FicsitFarming/Recipes/Plots/Water/Recipe_FF_Water_Crop_{c}.Recipe_FF_Water_Crop_{c}_C")\
        .Products(Item(f"FF_Crop_{c}", 4), Item("FF_BiomassCapsule", 2), patch=True)\
        .Done()
    Recipe("Fert_" + c).PatchAt(f"/FicsitFarming/Recipes/Plots/Fertilized/Recipe_FF_Fert_Crop_{c}.Recipe_FF_Fert_Crop_{c}_C")\
        .Products(Item(f"FF_Crop_{c}", 20), Item("FF_BiomassCapsule", 5), patch=True)\
        .Done()


Recipe("WheatOil").SetName("Wheat Oil Extraction").Category("Bio Refinement")\
    .Ingredients(Item("FF_WheatSeed", 12)).Products(Item("WheatSeedOil", 3000))\
    .Time(6).In(Machine.Packager).Unlock("Schematic_9-1_C").Done()
Recipe("DilutedTimeCrystal").SetName("Diluted Time Crystal").Category("Bio Refinement")\
    .Ingredients(Item("Diamond", 2), Item("WheatSeedOil", 80000)).Products(Item("TimeCrystal", 2))\
    .Time(20).VarPower(100, 300).In(Machine.Converter).Unlock("Schematic_9-1_C").Done()