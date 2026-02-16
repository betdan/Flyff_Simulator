import cv2
import numpy as np
import pyautogui

def capturador():

    screen_width, screen_height = pyautogui.size()
    height_captura = int(screen_height * 0.1)
    y_inicio = int(screen_height * 0.9)
    width_captura = int(screen_width * 0.5)
    x_inicio = int((screen_width - width_captura) / 2)

    region = (x_inicio, y_inicio, width_captura, height_captura)

    screen = np.array(pyautogui.screenshot(region=region))
    screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    bajo_verde, alto_verde = np.array([40, 40, 40]), np.array([80, 255, 255]) 

    mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)

    img_mod = np.zeros_like(screen_bgr)
    img_mod[mascara_verde > 0] = [255, 255, 255]         # Verde a -> Blanco
    cv2.imwrite("Images\\Debug\\" + "mascara_mensaje.png", img_mod)

    
if __name__ == "__main__":
    capturador()