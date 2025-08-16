from Lib.recipe import Recipe
from Lib.mod import Mod
from Lib.cdo import CDO

Mod.Target = "category"
for i, c in enumerate([
    "/Architecture02/Fences/FenceInd_2M/Desc_FenceInd_2M.Desc_FenceInd_2M_C",
    "/Architecture02/Fences/FenceInd_4M/Desc_FenceInd_4M.Desc_FenceInd_4M_C",
    "/Architecture/Fences/FenceInd_Ext/Desc_IndustrialRailing_Ext_Corner.Desc_IndustrialRailing_Ext_Corner_C",
    "/Architecture/Fences/FenceInd_Int/Desc_IndustrialRailing_Int_Corner.Desc_IndustrialRailing_Int_Corner_C",
    "/Architecture/Fences/FenceMod/Desc_ModernRailing_Corner.Desc_ModernRailing_Corner_C"]):

    CDO("ArchitechPlusFences" + str(i), c).Category("/Game/FactoryGame/Interface/UI/InGame/BuildMenu/BuildCategories/BC_Decor.BC_Decor_C").Done()