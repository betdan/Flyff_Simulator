import cv2
import numpy as np

from utils.config import Config

def capturaDesconectado():
    config = Config()
    debug = config.debug
    if debug: print("<<<<< Funcion capturaDesconectado >>>>>>")

    img_patron_path = config["folder_images"] + config["images"]["img_desconectado"]
    if debug: print("img_patron_path:", img_patron_path)

    try:
        import pyautogui

        screen_width, screen_height = pyautogui.size()

        width_captura = int(screen_width) / 2
        height_captura = int(screen_height) / 3
        x_inicio, y_inicio = width_captura/2, 100

        region = (x_inicio, y_inicio, width_captura, height_captura)

        screen = np.array(pyautogui.screenshot(region=region))

        screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
        screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

        bajo_amarillo = np.array([22, 85, 85])
        alto_amarillo = np.array([30, 255, 255])

        mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)

        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_amarilla > 0] = [255, 255, 255]

        screen_gray = cv2.cvtColor(img_mod, cv2.COLOR_BGR2GRAY)

        if debug: cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "screenshot_capturaDesconectado_masked.png", img_mod)

        mean_value = np.mean(screen_gray)

        if debug:
            print(f"Valor medio: {mean_value}")

        if mean_value <= 2:
            return True

        template = cv2.imread(img_patron_path, cv2.IMREAD_GRAYSCALE)        
        res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
        loc = np.where(res >= 1)

        if debug: print(f"loc[Status]: {loc}")

        if len(loc[0]) > 0:
            if debug: print("Encontro el patron de desconectado")
            return True
        else:
            if debug: print("No encontro el patron de desconectado")
            return False

    except Exception as e:
        print(f"Error: {str(e)}")
        return True