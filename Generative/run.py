import shutil
import os
import json
import time
import subprocess
from pathlib import Path

SATISFACTORY = "FactoryGameSteam.exe"
Paths = ["F:\\SteamLibrary\\steamapps\\common\\Satisfactory\\FactoryGameSteam.exe"]

def FindExeInSystem():
  task = os.popen('tasklist /nh /fi "IMAGENAME eq "' + SATISFACTORY).read()
  return SATISFACTORY in task

def RunExe():
  for path in Paths:
    if os.path.isfile(path):
      os.startfile(path)
      print("Run SATISFACTORY")
      return
  print("No SATISFACTORY in path.")

import content
time.sleep(.500)
if not (FindExeInSystem()):
  RunExe()
else:
  print("\Satisfactory already running please close") 
    
time.sleep(5.000)

