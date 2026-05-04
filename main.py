import os
import eel

from engine.features import *
from engine.command import *

def start():

    eel.init("www")

    PlayAssistantSound()


    os.system('start msedge.exe -app="http://localhost8000/index.html"')

    eel.start('index.html', mode='edge', host='localhost', block=True)