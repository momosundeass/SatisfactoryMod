from Lib.schematic import Schematic
from Lib.item import Item
from Lib.mod import Mod

Mod.Target = "MamPowerShard"

Schematic("Nuclear2").PatchAt("/VanillaUpgrades/Research/Nodes/Power/NuclearPlant/VanillaUpgrades_Node_NuclearPlant_2.VanillaUpgrades_Node_NuclearPlant_2_C")\
.Cost([Item("SpaceElevatorPart_9", 150),
    Item("MotorLightweight", 150),
    Item("SyntheticPowerShard", 150)
], patch = True).Done()
Schematic("Nuclear3").PatchAt("/VanillaUpgrades/Research/Nodes/Power/NuclearPlant/VanillaUpgrades_Node_NuclearPlant_3.VanillaUpgrades_Node_NuclearPlant_3_C")\
.Cost([Item("SpaceElevatorPart_9", 200),
    Item("TemporalProcessor", 50),
    Item("SyntheticPowerShard", 600)
], patch = True).Done()

Schematic("ParticleAccelerator2").PatchAt("/VanillaUpgrades/Research/Nodes/Manufacturing/ParticleAccelerator/VanillaUpgrades_Node_ParticleAccelerator_2.VanillaUpgrades_Node_ParticleAccelerator_2_C")\
.Cost([Item("FicsiteMesh", 200),
    Item("SpaceElevatorPart_9", 50),
    Item("SyntheticPowerShard", 150)
], patch = True).Done()
Schematic("ParticleAccelerator3").PatchAt("/VanillaUpgrades/Research/Nodes/Manufacturing/ParticleAccelerator/VanillaUpgrades_Node_ParticleAccelerator_3.VanillaUpgrades_Node_ParticleAccelerator_3_C")\
.Cost([Item("FicsiteMesh", 400),
    Item("SpaceElevatorPart_9", 100),
    Item("SyntheticPowerShard", 450)
], patch = True).Done()

Schematic("Converter2").PatchAt("/VanillaUpgrades/Research/Nodes/Manufacturing/Converter/VanillaUpgrades_Node_Converter_2.VanillaUpgrades_Node_Converter_2_C")\
.Cost([Item("FicsiteMesh", 400),
    Item("TimeCrystal", 100),
    Item("SyntheticPowerShard", 150)
], patch = True).Done()
Schematic("Converter3").PatchAt("/VanillaUpgrades/Research/Nodes/Manufacturing/Converter/VanillaUpgrades_Node_Converter_3.VanillaUpgrades_Node_Converter_3_C")\
.Cost([Item("FicsiteMesh", 1000),
    Item("TemporalProcessor", 100),
    Item("SyntheticPowerShard", 450)
], patch = True).Done()

Schematic("Encoder2").PatchAt("/VanillaUpgrades/Research/Nodes/Manufacturing/Encoder/VanillaUpgrades_Node_Encoder_2.VanillaUpgrades_Node_Encoder_2_C")\
.Cost([Item("SAMFluctuator", 200),
    Item("TemporalProcessor", 50),
    Item("SyntheticPowerShard", 150)
], patch = True).Done()
Schematic("Encoder3").PatchAt("/VanillaUpgrades/Research/Nodes/Manufacturing/Encoder/VanillaUpgrades_Node_Encoder_3.VanillaUpgrades_Node_Encoder_3_C")\
.Cost([Item("SAMFluctuator", 1000),
    Item("TemporalProcessor", 100),
    Item("SyntheticPowerShard", 600)
], patch = True).Done()