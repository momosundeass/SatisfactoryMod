import json 

class Item:
    def __init__(self, shortName: str, amount: int):
        self.Item = "Desc_" + shortName + "_C"
        self.Amount = amount

    def ToJson(self):
        return self.__dict__