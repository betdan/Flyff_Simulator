import pyautogui
import time
import threading
import mss
import cv2
import numpy as np

from Analizar import seleccionMob, capturaVida, obstaculo, capturaSinMP, deOtroJugador, buscarPatron
from Movimientos import presionaTecla, presionaTeclas, esperar
from Movimientos.movement_manager import movement_manager as mov

pyautogui.FAILSAFE = False

from utils.config import Config

def mob(x, y, cl, img_patron, selRojo, selRojoAnterior):
    config = Config()
    debug = config.debug
    res = True

    if debug: 
        print(f"<<<<<< Iniciando función mob.py:mob(x={x}, y={y}) >>>>>>")

    pyautogui.click(x, y, clicks=cl, interval=0.1)
    pyautogui.click(button='right', clicks=1, interval=0.1)

    #time.sleep(0.2)

    if seleccionMob.seleccionMob():
        vueltas = 0
        #with mss.mss() as sct:
        while seleccionMob.seleccionMob():
            if debug: print(f"Ciclo de ataque, vuelta: {vueltas}")
                
            vueltas += 1

            # Ejecuta tareas de verificación en paralelo
            hilo_curarse = threading.Thread(target=tarea_curarse, args=(vueltas,))
            hilo_obstaculo = threading.Thread(target=tarea_obstaculo, args=())
            hilo_otroJugador = threading.Thread(target=tarea_otroJugador, args=())
            hilo_mobs_rojos = threading.Thread(target=tarea_mobs_rojos, args=(selRojoAnterior, vueltas, config))

            hilo_curarse.start()
            hilo_obstaculo.start()
            hilo_otroJugador.start()
            hilo_mobs_rojos.start()

            hilo_curarse.join()
            hilo_obstaculo.join()
            hilo_otroJugador.join()
            hilo_mobs_rojos.join()
                
                # Lógica de ataque (ej. presionar tecla de habilidad)
                # if vueltas in (1,3,5,11,13,15,21,23,25):
                #    presionaTecla.presionaTecla("3",debug)

            if vueltas >= 25: # Timeout para evitar bucles infinitos
                print("[WARN] Se alcanzó el límite de vueltas en el ciclo de ataque. Forzando salida.")
                presionaTecla.presionaTecla("esc")
                break
        
        if config["recolectaManual"]:
            pass # TODO: Implementar recolecta en MovementManager si es necesario, o importar recolecta si aun existe.
            # recolecta.recolecta()
    else:
        time.sleep(0.1)
        presionaTecla.presionaTecla("s")
        res = False

    return res

def tarea_curarse(vueltas):
    if vueltas == 7 or not capturaVida.capturaVida():
        presionaTeclas.cambiarVentana()
        time.sleep(0.2)
        presionaTecla.presionaTecla("1")
        time.sleep(0.2)
        presionaTeclas.cambiarVentana()
        time.sleep(0.5)

def tarea_obstaculo():
    if obstaculo.obstaculo():
        presionaTecla.presionaTecla("esc")
        for vuelta in range(1, 10):
            presionaTecla.presionaTecla("1")
        mov.diagonal3("4")

def tarea_otroJugador():
    if deOtroJugador.deOtroJugador():
        presionaTecla.presionaTecla("esc")
        for vuelta in range(1, 5):
            presionaTecla.presionaTecla("1")

def tarea_sinMP():
    if capturaSinMP.capturaSinMP():
        presionaTecla.presionaTecla("9")

def tarea_mobs_rojos(selRojoAnterior, vueltas, config):
    debug = config.debug
    if debug: print("==== [DEBUG] tarea_mobs_rojos START ====")
    if debug: print(f"[DEBUG] selRojo: {selRojoAnterior}")

    screen_width, screen_height = pyautogui.size()
    if debug: print(f"[DEBUG] Screen size: {screen_width}x{screen_height}")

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
    region_mss = {
        "top": y_inicio,
        "left": x_inicio,
        "width": width_captura,
        "height": height_captura
    }

    if debug: print(f"[DEBUG] Región captura (tuple): {region}")
    if debug: print(f"[DEBUG] Región captura (mss): {region_mss}")

    # Captura de pantalla optimizada con MSS
    with mss.mss() as sct:
        sct_img = sct.grab(region_mss)
        screen_bgra = np.array(sct_img)
        if debug: print(f"[DEBUG] Captura BGRA shape: {screen_bgra.shape}")

        screen_bgr = cv2.cvtColor(screen_bgra, cv2.COLOR_BGRA2BGR)

    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)
    if debug: print("[DEBUG] Conversión a HSV realizada")

    # Mascaras de colores
    bajo_rojo, alto_rojo = np.array([0, 150, 150]), np.array([5, 255, 255])
    bajo_amarillo, alto_amarillo = np.array([22, 85, 85]), np.array([30, 255, 255])
    bajo_verde, alto_verde = np.array([40, 40, 40]), np.array([80, 255, 255])
    bajo_marron, alto_marron = np.array([10, 100, 20]), np.array([20, 255, 200])

    mascara_roja = cv2.inRange(screen_hsv, bajo_rojo, alto_rojo)
    mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)
    mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)
    mascara_marron = cv2.inRange(screen_hsv, bajo_marron, alto_marron)

    if debug: print(f"[DEBUG] Pixeles rojos detectados: {np.count_nonzero(mascara_roja)}")
    if debug: print(f"[DEBUG] Pixeles amarillos detectados: {np.count_nonzero(mascara_amarilla)}")
    if debug: print(f"[DEBUG] Pixeles verdes detectados: {np.count_nonzero(mascara_verde)}")
    if debug: print(f"[DEBUG] Pixeles marrones detectados: {np.count_nonzero(mascara_marron)}")

    img_mod = np.zeros_like(screen_bgr)
    img_mod[mascara_marron > 0] = [0, 0, 0]
    img_mod[mascara_verde > 0] = [0, 0, 0]
    img_mod[mascara_amarilla > 0] = [0, 0, 0]
    img_mod[mascara_roja > 0] = [255, 255, 255]

    if debug: print("[DEBUG] Imagen modificada creada (rojo->blanco, otros->negro)")
    if debug: cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "screenshot_tarea_mobs_rojos.png",img_mod)

    mobs = buscarPatron.buscar_patron_rojos(img_mod, 0, 50, 0.85)

    if debug: print(f"[DEBUG] Mobs encontrados: {len(mobs)}")

    detectado = False

    if selRojoAnterior:
        if debug: print("[DEBUG] Modo selRojo=True (requiere más de 1 mob)")
        if len(mobs) > 1:
            detectado = True
    else:
        if debug: print("[DEBUG] Modo selRojo=False (requiere al menos 1 mob)")
        if len(mobs) > 0:
            detectado = True

    if debug: print(f"[DEBUG] detectado = {detectado}")
    if debug: print(f"[DEBUG] vueltas = {vueltas}")

    if detectado:
        if debug: print("[WARN] ¡Mob Rojo Detectado! Cancelando.")
        presionaTecla.presionaTecla("esc")
    else:
        if debug: print("[DEBUG] No se detectaron mobs rojos, rotando mouse.")
        if vueltas < 3:
            mov.rotaMouse()

    if debug: print("==== [DEBUG] tarea_mobs_rojos END ====\n")

