import cv2
import numpy as np
import pyautogui
import mss
import time
from concurrent.futures import ThreadPoolExecutor
from Seleccion import mob
from Movimientos import esperar
from Analizar.buscarPatron import buscar_patron_rojos, buscar_patron
from Analizar.ordenamiento import ordenar_ubicaciones

from utils.config import Config

def captura(alternador=False, selRojo=False):
    config = Config()
    debug = config["debug"]
    if debug: print("captura")

    ataco = False
    selRojoAnterior = selRojo

    if debug: print("recolectaManual" + config["recolectaManual"])
    if config["recolectaManual"]:
        selRojo = False
        usar_medio = False
        alternador = False

    screen_width, screen_height = pyautogui.size()

    if debug:
        print(screen_width)
        print(screen_height)

    width_captura = int(screen_width * 0.92)
    height_captura = int(screen_height * 0.55)
    x_inicio, y_inicio = 0, 50
    region = (x_inicio, y_inicio, width_captura, height_captura)
    region_mss = {"top": y_inicio, "left": x_inicio, "width": width_captura, "height": height_captura}

    # Captura de pantalla optimizada con MSS
    with mss.mss() as sct:
        sct_img = sct.grab(region_mss)
        screen_bgra = np.array(sct_img)
        screen_bgr = cv2.cvtColor(screen_bgra, cv2.COLOR_BGRA2BGR)

    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    if debug: cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "captura_original_mss.png", screen_bgr)

    # Máscaras de colores
    bajo_rojo, alto_rojo = np.array([0, 150, 150]), np.array([5, 255, 255])
    bajo_amarillo, alto_amarillo = np.array([22, 85, 85]), np.array([30, 255, 255])
    bajo_verde, alto_verde = np.array([40, 40, 40]), np.array([80, 255, 255]) 
    bajo_marron, alto_marron = np.array([10, 100, 20]), np.array([20, 255, 200])

    mascara_roja = cv2.inRange(screen_hsv, bajo_rojo, alto_rojo)
    mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)
    mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)
    mascara_marron = cv2.inRange(screen_hsv, bajo_marron, alto_marron)

    def tarea1():
        start = time.time()
        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_marron > 0] = [0, 0, 0]          # Marrón -> Negro
        img_mod[mascara_verde > 0] = [0, 0, 0]           # Verde a -> Negro
        img_mod[mascara_amarilla > 0] = [0, 0, 0]        # Amarillo -> Negro
        if debug: cv2.imwrite(config["folder_images"] + "mascara_amarilla_1.png", img_mod)
        img_mod[mascara_roja > 0] = [255, 255, 255]      # Rojo -> Blanco
        if debug: cv2.imwrite(config["folder_images"] + "mascara_final_1.png", img_mod)
        resultado = buscar_patron_rojos(img_mod, x_inicio, y_inicio, 0.85)
        end = time.time()
        if debug: print(f"Tarea 1 ejecutada en {end - start:.2f} segundos")
        return resultado

    def tarea2():
        start = time.time()
        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_amarilla > 0] = [255, 255, 255]      # Amarillo -> Blanco
        if debug: cv2.imwrite(config["folder_images"] + "mascara_final_2.png", img_mod)
        resultado = buscar_patron(img_mod, x_inicio, y_inicio, 0.8)
        end = time.time()
        if debug: print(f"Tarea 2 ejecutada en {end - start:.2f} segundos")
        return resultado

    with ThreadPoolExecutor(max_workers=2) as executor:
        f1 = executor.submit(tarea1)
        f2 = executor.submit(tarea2)
        ubicaciones1 = f1.result()
        ubicaciones2 = f2.result()

    if debug: print("len(ubicaciones1):", len(ubicaciones1))
    if debug: print("len(ubicaciones2):", len(ubicaciones2))
    
    if debug: print("selRojo:", selRojo)

    if selRojo and len(ubicaciones1) < 2:
        if debug: print("Entro opcion 1")
        alternador = False
        ubicaciones1 = []

    if not selRojo and len(ubicaciones1) > 0:
        if debug: print("Entro opcion 2")
        alternador = False
        
    if debug: print("usar_medio:", alternador)

    if alternador and len(ubicaciones1) < 2:
        ubicaciones1 = []

    if alternador and len(ubicaciones2) < 2:
        ubicaciones2 = []

    if len(ubicaciones1) > 0:
        if debug: print("Entro opcion 3")
        ubicaciones = ubicaciones1
        selRojo = True
    else:
        if debug: print("Entro opcion4")
        ubicaciones = ubicaciones2
        selRojo = False

    if debug:
        if (alternador and len(ubicaciones1) > 1) or (not alternador and len(ubicaciones1) > 0) :
            print("Ubicaciones1")
        else:
            print("Ubicaciones2")

    if not ubicaciones:
        if debug: print("No se encontraron mobs.")
        return ataco, selRojo

    if debug: print("Ubicaciones detectadas:", ubicaciones)

    centro_x = x_inicio + width_captura // 2
    centro_y = y_inicio + height_captura // 2

    if len(ubicaciones) > 1:
        ubicaciones_ordenadas = ordenar_ubicaciones(ubicaciones)
    else:
        ubicaciones_ordenadas = ubicaciones
    if debug: print("Ubicaciones ordenadas:", ubicaciones_ordenadas)

    if not ubicaciones_ordenadas:
        if debug: print("No mobs en el rango establecido.")
        return ataco, selRojo


    ubicacion = ubicaciones_ordenadas[1] if alternador and len(ubicaciones_ordenadas) > 1 else ubicaciones_ordenadas[0]
    pt_x, pt_y, img_mob_path, dx, dy, template = ubicacion

    if debug:
        screen_dbg = np.array(pyautogui.screenshot())
        cv2.rectangle(screen_dbg, (pt_x, pt_y), (pt_x + template.shape[1], pt_y + template.shape[0]), (0, 255, 0), 2)
        cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "screenshot_mob_detectado.png", cv2.cvtColor(screen_dbg, cv2.COLOR_RGB2BGR))

    x1, y1 = pt_x, pt_y
    x2, y2 = pt_x + template.shape[1], pt_y + template.shape[0]
    centro_x = (x1 + x2) // 2 + dx
    centro_y = (y1 + y2) // 2 + dy

    if mob.mob(centro_x, centro_y, 1, img_mob_path, selRojo, selRojoAnterior):
        if debug: print("--------------------- ATACANDO ---------------------")
        ataco = True
    else:
        selRojo = False
        if debug: print("NO ATACA")
        ataco = False

    return ataco, selRojo