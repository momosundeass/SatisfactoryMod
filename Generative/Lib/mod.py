class Mod:
    Target = ""

def GetModDir():
    mod = Mod.Target + "/"
    if Mod.Target == "":
        mod = ""
    return mod
        