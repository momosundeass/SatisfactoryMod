from Lib.mod import Mod
from Lib.recipe import Recipe
from Lib.machine import Machine
from Lib.item import Item

Mod.Target = "vanilla"
Recipe("SulfuricIronRod").SetName("Iron Leached Rod").Category("Components")\
    .Ingredients(Item("SulfuricAcid", 3000), Item("IronIngot", 2)).Products(Item("IronRod", 5))\
    .In(Machine.Refinery).Time(12).Alternate("Schematic_FF_Tier6_2_C").Done()

Recipe("SulfuricSteelRod").SetName("Steel Leached Rod").Category("Components")\
    .Ingredients(Item("SulfuricAcid", 3000), Item("SteelIngot", 2)).Products(Item("IronRod", 10))\
    .In(Machine.Refinery).Time(12).Alternate("Schematic_FF_Tier6_2_C").Done()