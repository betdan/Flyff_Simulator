import json
import cv2
import numpy as np
import pyautogui
from ..Analizar.buscarPatron import (buscar_patron_rojos)

def cargar_configuracion():
    with open('config.json') as f:
        return json.load(f)

def capturador(config):
    screen_width, screen_height = pyautogui.size()

    width_captura = int(screen_width * 0.4)
    height_captura = int(screen_height * 0.35)

    x_inicio = int((screen_width - width_captura) / 2)

    offset_arriba = int(screen_height * 0.05)
    y_inicio = int(
        (screen_height / 2)
        - (height_captura / 2)
        - offset_arriba
    )

    region = (x_inicio, y_inicio, width_captura, height_captura)

    screen = np.array(pyautogui.screenshot(region=region))

    screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    bajo_rojo1, alto_rojo1 = np.array([0, 150, 150]), np.array([5, 255, 255])

    mascara_roja = cv2.inRange(screen_hsv, bajo_rojo1, alto_rojo1)
    
    img_mod = np.zeros_like(screen_bgr)
    img_mod[mascara_roja > 0] = [255, 255, 255]
    cv2.imwrite("Images\\Debug\\" + "mascara_centro.png", img_mod)
    
    ubicaciones = buscar_patron_rojos(img_mod, config, x_inicio, y_inicio, 0.85)
    
    if len(ubicaciones) > 1:
        print("Ubicaciones encontradas:")
        for ubicacion in ubicaciones:
            print(ubicacion)

if __name__ == "__main__":
    config = cargar_configuracion()
    capturador(config)
