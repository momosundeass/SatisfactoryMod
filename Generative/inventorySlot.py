from Lib.item import Item
from Lib.mod import Mod
from Lib.schematic import Schematic

Mod.Target = "InventorySlot"

invs = [
    (3, 3),
    (5, 11),
    (8, 20),
    (10, 40),
    (13, 60)
]

for index, i in enumerate(invs):
    level = str(index + 1)

    sch = Schematic("InvSlot" + str(index), "ResourceSink").SetName("Pocket Expansion " + level)\
    .Coupon("SC_RSS_Statues", "SC_RSS_Storage", i[1]).Order(1000 + index)\
    .Visual("Desc_FluidCanister_C")\
    .InvSlot(i[0])

    if index != 0:
        sch.Depend("Schematic_InvSlot" + str(index - 1))

    sch.Done()
