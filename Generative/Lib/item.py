import json 

class Item:
    def __init__(self, shortName: str, amount:int = 1):
        self.Item = "Desc_" + shortName + "_C"
        self.Amount = amount

    def ItemPerMinute(self, timeInSecond):
        time:int = 0
        if type(timeInSecond) == int:
            time = timeInSecond
        elif "ManufacturingDuration" in timeInSecond.__dict__:
            time = timeInSecond.ManufacturingDuration
        else:
            time = 6
            
        self.IPM = 60 / time * self.Amount 
        return 

    def ToJson(self):
        return self.__dict__