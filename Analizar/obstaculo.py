import cv2
import numpy as np
import pyautogui
from Analizar import capturaStatus
from Movimientos import presionaTecla

def _create_red_mask(image_hsv):
    """Creates a mask for red color in an HSV image."""
    lower_red_1 = np.array([0, 120, 70])
    upper_red_1 = np.array([10, 255, 255])
    mask1 = cv2.inRange(image_hsv, lower_red_1, upper_red_1)

    lower_red_2 = np.array([170, 120, 70])
    upper_red_2 = np.array([180, 255, 255])
    mask2 = cv2.inRange(image_hsv, lower_red_2, upper_red_2)

    return mask1 + mask2


from utils.config import Config

def obstaculo(screenshot_rgb=None):
    config = Config()
    debug = config.debug
    if debug:
        print("--- Analizando Obstáculo (Método de Máscara de Color) ---")

    # 1. Cargar la plantilla
    img_patron_path = config["folder_images"] + config["images"]["img_no_puedes_atacar"]
    if debug:
        print(f"img_patron_path: {img_patron_path}")

    template_bgr = cv2.imread(img_patron_path)
    if template_bgr is None:
        print(f"Error: No se pudo cargar la imagen de la plantilla: {img_patron_path}")
        return False

    # 2. Definir la región consistente de análisis (mitad inferior izquierda)
    screen_width, screen_height = pyautogui.size()
    region = (0, int(screen_height // 2), int(screen_width // 2), int(screen_height // 2))

    # 3. Obtener la captura de pantalla y asegurar formato BGR
    if screenshot_rgb is None:
        # Captura directa de la región
        screenshot_bgr = cv2.cvtColor(np.array(pyautogui.screenshot(region=region)), cv2.COLOR_RGB2BGR)
    else:
        # Usa la captura completa y recorta región
        x, y, width, height = region
        screenshot_full_bgr = cv2.cvtColor(screenshot_rgb, cv2.COLOR_RGB2BGR)
        screenshot_bgr = screenshot_full_bgr[y:y+height, x:x+width]

    # 4. Validar el estado del juego (opcional)
    #if not capturaStatus.capturaStatus(config):
    #    presionaTecla.presionaTecla("t", debug)

    # 5. Convertir imágenes a HSV
    template_hsv = cv2.cvtColor(template_bgr, cv2.COLOR_BGR2HSV)
    screen_hsv = cv2.cvtColor(screenshot_bgr, cv2.COLOR_BGR2HSV)

    # 6. Crear máscaras rojas
    mask_template = _create_red_mask(template_hsv)
    mask_screen = _create_red_mask(screen_hsv)

    if debug:
        cv2.imwrite(config["folder_images"] + "debug_mask_template_obstaculo.png", mask_template)
        cv2.imwrite(config["folder_images"] + "debug_mask_screen_obstaculo.png", mask_screen)

    # 7. Si no hay rojos, usar escala de grises
    if cv2.countNonZero(mask_template) == 0:
        if debug:
            print("La plantilla no contiene píxeles rojos. Usando escala de grises.")
        template_gray = cv2.cvtColor(template_bgr, cv2.COLOR_BGR2GRAY)
        screen_gray = cv2.cvtColor(screenshot_bgr, cv2.COLOR_BGR2GRAY)
        res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    else:
        res = cv2.matchTemplate(mask_screen, mask_template, cv2.TM_CCOEFF_NORMED)

    threshold = 0.8
    loc = np.where(res >= threshold)

    if debug:
        print(f"Resultado de coincidencia: {np.max(res):.2f} (umbral: {threshold})")

    if len(loc[0]) > 0:
        if debug: print("Encontró el patrón de obstáculo.")
        return True
    else:
        if debug: print("No encontró el patrón de obstáculo.")
        return False
