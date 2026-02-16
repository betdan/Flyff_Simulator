import cv2 
import numpy as np
import pyautogui
import time
import math

from utils.config import Config

def detectar_diferencias_por_movimiento():
    config = Config()
    debug = config.debug
    # Definir región de captura
    screen_width, screen_height = pyautogui.size()
    width_captura = screen_width - 800
    height_captura = int(screen_height * 0.30)
    x_inicio = 400
    y_inicio = 80
    region = (x_inicio, y_inicio, width_captura, height_captura)

    # Centro de la región
    centro_region_x = width_captura // 2
    centro_region_y = height_captura // 2

    # Captura pantalla 1
    screen1 = np.array(pyautogui.screenshot(region=region))
    img1 = cv2.cvtColor(screen1, cv2.COLOR_RGB2GRAY)

    # Espera 5 segundos
    time.sleep(5)

    # Captura pantalla 2
    screen2 = np.array(pyautogui.screenshot(region=region))
    img2 = cv2.cvtColor(screen2, cv2.COLOR_RGB2GRAY)

    # Detectar diferencias
    diff = cv2.absdiff(img1, img2)
    _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)

    # Encontrar contornos
    contornos, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Dibujar rectángulos y guardar centros
    output = screen2.copy()
    cambios_detectados = False
    centros = []

    for contorno in contornos:
        if cv2.contourArea(contorno) > 100:  # Ignorar cambios pequeños
            x, y, w, h = cv2.boundingRect(contorno)
            cv2.rectangle(output, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cambios_detectados = True

            # Centro del contorno (relativo a la región)
            cx = x + w // 2
            cy = y + h // 2

            # Guardar centro con distancia al centro de la región
            distancia = math.sqrt((cx - centro_region_x) ** 2 + (cy - centro_region_y) ** 2)
            centros.append(((cx, cy), distancia))

    # Ordenar por distancia al centro
    centros.sort(key=lambda c: c[1])

    if centros:
        # Coordenadas absolutas en la pantalla
        click_x = x_inicio + centros[0][0][0]
        click_y = y_inicio + centros[0][0][1]

        # Hacer clic en el más cercano al centro
        pyautogui.click(click_x, click_y)

    # Guardar imagen con diferencias marcadas
    cv2.imwrite("movimientos_detectados.png", cv2.cvtColor(output, cv2.COLOR_RGB2BGR))

    if config.get("debug"):
        print("Centros ordenados por distancia:", centros)
        print("Captura guardada como movimientos_detectados.png")

    return cambios_detectados

# Ejemplo de uso
#config = {
#    "debug": True,
#    "folder_images": "Images\\"
#}

#hubo_cambios = detectar_diferencias_por_movimiento(config)
#print("¿Se detectaron diferencias?:", hubo_cambios)
