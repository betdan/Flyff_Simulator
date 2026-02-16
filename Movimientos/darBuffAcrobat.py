import pyautogui
import time
from concurrent.futures import ThreadPoolExecutor
from Analizar import capturaVida, capturaSinMP
from Movimientos import presionaTecla

pyautogui.FAILSAFE = False

from utils.config import Config

def darBuffAcrobat(): 
    config = Config()
    debug = config.debug
    if debug:
        print("Buff")

    acciones_especiales = {
        1: '3',
        2: '4',
        3: '5'
    }

    for vuelta in range(1,4):
        if capturaVida.capturaVida():
            presionaTecla.presionaTecla("1")

        if vuelta in acciones_especiales:
            pyautogui.press(acciones_especiales[vuelta])
            time.sleep(1.0)

