import pyautogui
import time
from Analizar import capturaVida
from Movimientos import presionaTecla


from utils.config import Config

def recolecta():
    config = Config()
    debug = config.debug
    if debug: print("<<<<< Funcion recolecta >>>>>")

    contador = 0
    while contador <= 3:
        contador += 1

        if not capturaVida.capturaVida():
            presionaTecla.presionaTecla("8")

        pyautogui.press('2')
        time.sleep(0.5)

