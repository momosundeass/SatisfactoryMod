from enum import Enum

class Machine(str, Enum):
    Constructor = "Build_ConstructorMk1"
    Smelter = "Build_SmelterMk1"
    Assembler = "Build_AssemblerMk1"
    Converter = "Build_Converter"
    Refinery = "Build_OilRefinery"
    Blender = "Build_Blender"
    Encoder = "Build_QuantumEncoder"
    Packager = "Build_Packager"
