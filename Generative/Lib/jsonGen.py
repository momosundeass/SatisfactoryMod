
from Lib import recipe
from Lib import schematic
from Lib import cdo
import json
import os

def ToJson(obj, path):
    j = json.dumps(obj, cls=MyEncoder, indent=4)
    if obj.isPatch:
        j = "/" + obj.patch + "\n" + j

    try:
        folder_path = os.path.dirname(path)
        os.makedirs(folder_path, exist_ok=True)
    except OSError as e:
        print(f"Error creating folder: {e}")

    try:
        if os.path.exists(path):
            os.remove(path)
        with open(path, "x") as f:
            f.write(j)
    except OSError as e:
        print(f"Write file error: {e}")

class MyEncoder(json.JSONEncoder):
        def default(self, obj):
            if isinstance(obj, recipe.Recipe)\
            or isinstance(obj, schematic.Schematic)\
            or isinstance(obj, cdo.CDO):
                return obj.ToJson()
            return json.JSONEncoder.default(self, obj)