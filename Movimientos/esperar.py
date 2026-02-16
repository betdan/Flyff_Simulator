import pyautogui
import time
from concurrent.futures import ThreadPoolExecutor
from Analizar import capturaVida, capturaSinMP
from Movimientos import presionaTecla, presionaTeclas

pyautogui.FAILSAFE = False

from utils.config import Config

def esperar(tiempo): 
    config = Config()
    debug = config.debug
    if debug: print("esperar")

    time.sleep(tiempo)
  
def esperarConVida(tiempo): 
    config = Config()
    debug = config.debug
    if debug: print("esperar")

    inicio = time.time()
    fin = inicio + tiempo

    contador = 0
    for _ in iter(int, 1):
        ahora = time.time()
        if ahora >= fin:
            break

        if not capturaVida.capturaVida():
            presionaTecla.presionaTecla("1")

        contador += 1
        time.sleep(0.5) 
