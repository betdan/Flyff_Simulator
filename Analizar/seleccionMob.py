import numpy as np
import cv2
import mss
from Movimientos import esperar

from utils.config import Config

def seleccionMob():
    """
    Detecta si un mob está seleccionado, verificando la presencia de patrones de ataque.
    Usa MSS para capturas de pantalla rápidas y eficientes.
    """
    config = Config()
    debug = config.debug
    img_patrones_ataques = config["images"]["images_patron_ataque"]
    images_patrones_activos = {k: v for k, v in img_patrones_ataques.items() if v["Estado"]}

    if debug: print("<<<<< Iniciando funcion seleccionMob >>>>>>")

    try:
        import pyautogui
        screen_width, screen_height = pyautogui.size()
        
        # Define una región más pequeña y centrada donde aparece el nombre del mob
        region = {
            "top": int(screen_height * 0.47),
            "left": 0,
            "width": int(screen_width * 0.47),
            "height": int(screen_height * 0.47)
        }
        
        # Pre-carga las plantillas una sola vez para mejorar el rendimiento
        templates = {}
        for Nombre, detalles in images_patrones_activos.items():
            img_path = config["folder_images"] + config["folder_images_ataque"] + detalles["Nombre"]
            templates[Nombre] = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if templates[Nombre] is None and debug:
                print(f"[WARN] No se pudo cargar la plantilla: {img_path}")

        # Captura de pantalla con MSS
        with mss.mss() as sct:
            sct_img = sct.grab(region)
            screen_bgr = np.array(sct_img)
            
        # Procesa la imagen para aislar el color del nombre del mob (amarillo)
        screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)
        bajo_amarillo = np.array([22, 85, 85])
        alto_amarillo = np.array([30, 255, 255])
        mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)
        
        if debug: 
            cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "screenshot_seleccionMob_masked.png", mascara_amarilla)

        # Si la máscara está casi vacía, es muy probable que no haya nada seleccionado
        mean_value = np.mean(mascara_amarilla)
        if debug: print(f"  - Valor medio de la máscara amarilla: {mean_value:.2f}")
        if mean_value < 1.0:
            return False

        # Busca cada plantilla en la captura enmascarada
        for Nombre, template_gray in templates.items():
            if template_gray is None: continue
            res = cv2.matchTemplate(mascara_amarilla, template_gray, cv2.TM_CCOEFF_NORMED)
            loc = np.where(res >= 0.8)
            if debug: print(f"  - Coincidencias para '{Nombre}': {len(loc[0])}")
            if len(loc[0]) > 0:
                return True  # Encontró un mob seleccionado

        return False  # Ningún mob detectado

    except Exception as e:
        print(f"[ERROR] en seleccionMob: {str(e)}")
        return False # Asumir que no hay mob si hay un error
