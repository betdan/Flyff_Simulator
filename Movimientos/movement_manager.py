import pyautogui
import time
import random
from utils.config import Config

class MovementManager:
    def __init__(self):
        pyautogui.FAILSAFE = False
        self.config = Config()

    def _log(self, message):
        if self.config.debug:
            print(f"[MOVEMENT] {message}")

    def rota(self):
        self._log("Rotando izquierda (teclado)")
        pyautogui.keyDown('left')
        time.sleep(0.4)
        pyautogui.keyUp('left')

    def rotaMouse(self):
        self._log("Rotando con mouse")
        
        DISTANCIA = 400
        TIEMPO = 0.1
        PAUSA_INICIAL = 0.5
        ALTO_ALEATORIO = random.uniform(1.9, 2.7)
        ANCHO_ALEATORIO = random.uniform(1.7, 2.7)
        
        time.sleep(PAUSA_INICIAL)

        ancho, alto = pyautogui.size()
        x_centro = ancho // ANCHO_ALEATORIO
        y_centro = alto // ALTO_ALEATORIO

        pyautogui.moveTo(x_centro, y_centro, duration=0.2)
        
        pyautogui.mouseDown(button='right')
        pyautogui.moveRel(DISTANCIA, 0, duration=TIEMPO)
        pyautogui.mouseUp(button='right')

        # if debug:
        #    print(f"Mouse arrastrado {DISTANCIA}px hacia la derecha en {TIEMPO}s desde ({x_centro},{y_centro})")


    def camina(self, tiempo):
        self._log(f"Caminando adelante por {tiempo}s")
        pyautogui.keyDown('w')
        time.sleep(tiempo)
        pyautogui.keyUp('w')

    def retrocede(self, tiempo):
        self._log(f"Retrocediendo por {tiempo}s")
        pyautogui.keyDown('s')
        time.sleep(tiempo)
        pyautogui.keyUp('s')

    def diagonal1(self, tiempo):
        self._log(f"Diagonal 1 (D -> W)")
        pyautogui.keyDown('d')
        time.sleep(tiempo/4)
        pyautogui.keyUp('d')
        pyautogui.keyDown('w')
        time.sleep(tiempo/2)
        pyautogui.keyUp('w')

    def diagonal2(self, tiempo):
        self._log(f"Diagonal 2 (D)")
        pyautogui.keyDown('d')
        time.sleep(1) # Original hardcoded
        pyautogui.keyUp('d')

    def diagonal3(self, tiempo):
        self._log(f"Diagonal 3 (D -> W fixed)")
        pyautogui.keyDown('d')
        time.sleep(0.3)
        pyautogui.keyUp('d')
        pyautogui.keyDown('w')
        time.sleep(1)
        pyautogui.keyUp('w')

movement_manager = MovementManager()
