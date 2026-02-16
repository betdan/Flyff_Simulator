import cv2
import numpy as np
import pyautogui
import time
from concurrent.futures import ThreadPoolExecutor

def capturador():

    screen_width, screen_height = pyautogui.size()
    width_captura = int(screen_width) / 2
    height_captura = int(screen_height) / 2
    #width_captura = int(screen_width) / 2
    #height_captura = int(screen_height) / 3
    x_inicio, y_inicio = 0, height_captura
    #x_inicio, y_inicio = 0, 0
    region = (x_inicio, y_inicio, width_captura, height_captura)


    # Captura pantalla
    screen = np.array(pyautogui.screenshot(region=region))
    screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    # Máscaras de colores
    bajo_rojo1, alto_rojo1 = np.array([0, 50, 50]), np.array([10, 255, 255])
    bajo_rojo2, alto_rojo2 = np.array([170, 50, 50]), np.array([255, 255, 255])
    bajo_amarillo, alto_amarillo = np.array([22, 85, 85]), np.array([30, 255, 255])
    bajo_verde, alto_verde = np.array([40, 40, 40]), np.array([80, 255, 255]) 
    bajo_marron, alto_marron = np.array([10, 100, 20]), np.array([20, 255, 200])

    mascara_roja = cv2.bitwise_or(
        cv2.inRange(screen_hsv, bajo_rojo1, alto_rojo1),
        cv2.inRange(screen_hsv, bajo_rojo2, alto_rojo2)
    )
    mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)
    mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)
    mascara_marron = cv2.inRange(screen_hsv, bajo_marron, alto_marron)

    def tarea1():
        start = time.time()
        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_marron > 0] = [0, 0, 0]          # Marrón -> Negro
        img_mod[mascara_verde > 0] = [0, 0, 0]         # Verde a -> Negro
        img_mod[mascara_amarilla > 0] = [0, 0, 0]        # Amarillo -> Negro
        img_mod[mascara_roja > 0] = [255, 255, 255]      # Rojo -> Blanco
        cv2.imwrite("Images\\Debug\\" + "mascara_final_1.png", img_mod)
        end = time.time()  # fin

    def tarea2():
        start = time.time()
        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_amarilla > 0] = [255, 255, 255]      # Amarillo -> Blanco
        cv2.imwrite("Images\\Debug\\" + "mascara_final_2.png", img_mod)
        end = time.time()
        
    # Ejecutar en paralelo
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(tarea1)
        executor.submit(tarea2)
    
if __name__ == "__main__":
    capturador()