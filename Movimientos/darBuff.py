import pyautogui
import time
from concurrent.futures import ThreadPoolExecutor
from Analizar import capturaVida, capturaSinMP, noHabilidad, volando
from Movimientos import presionaTecla, presionaTeclas
from Pantalla import seleccionaVentana

pyautogui.FAILSAFE = False

from utils.config import Config

def darBuff():
    config = Config()
    debug = config.debug
    
    if debug: print("[DEBUG] >>> Iniciando función darBuff")
    
    esConRM = config.get("esConRM", False)
    habilidades_config = config.get("habilidades", {})
    tiempos = habilidades_config.get("tiempos", {})
    teclas = habilidades_config.get("teclas", {})
    acciones_especiales = habilidades_config.get("buffs", {})

    cantidad_ids = len(acciones_especiales)

    if debug:
        print(f"[DEBUG] esConRM = {esConRM}")
        print(f"[DEBUG] cantidad_ids = {cantidad_ids}")
        print(f"[DEBUG] tiempos = {tiempos}")
        print(f"[DEBUG] teclas = {teclas}")
        print(f"[DEBUG] acciones_especiales = {acciones_especiales}")

    if esConRM:
        if debug: print("[DEBUG] Ejecutando bloque esConRM = True")
        #presionaTecla.presionaTecla(teclas.get("stop_buff", "0"), debug)
        #time.sleep(tiempos.get("cambiar_ventana_3", 3))
        #if volando.volando(config):
        #    if debug: print("[DEBUG] Personaje está volando, cambiando ventana")
        presionaTeclas.cambiarVentana()
        #else:
        #    if debug: print("[DEBUG] Personaje NO está volando, saliendo con False")
        #    return False

    time.sleep(tiempos.get("post_curar", 0.5))
    if debug: print("[DEBUG] Espera post_curar completada")

    acciones_especiales_int = {int(k): v for k, v in acciones_especiales.items()}
    if debug: print(f"[DEBUG] acciones_especiales_int = {acciones_especiales_int}")

    for vuelta in range(1, cantidad_ids + 1):
        if debug: print(f"\n[DEBUG] --- Iniciando vuelta {vuelta}/{cantidad_ids} ---")

        with ThreadPoolExecutor(max_workers=2) as executor:
            if debug: print("[DEBUG] Lanzando hilos para capturaSinMP y noHabilidad")
            future_mp = executor.submit(capturaSinMP.capturaSinMP)
            future_noHabilidad = executor.submit(noHabilidad.noHabilidad)

            tiene_sin_mp = future_mp.result()
            tiene_noHabilidad = future_noHabilidad.result()

        if debug:
            print(f"[DEBUG] Resultado tiene_sin_mp = {tiene_sin_mp}")
            print(f"[DEBUG] Resultado tiene_noHabilidad = {tiene_noHabilidad}")

        if tiene_noHabilidad:
            if debug: print("[DEBUG] Detectado sin habilidad → cambio de ventana y salida")
            presionaTeclas.cambiarVentana()
            time.sleep(tiempos.get("entre_buffs", 1.0))
            presionaTecla.presionaTecla(teclas.get("stop_buff", "0"))
            return False

        if tiene_sin_mp:
            if debug: print("[DEBUG] Detectado sin MP → usando poción de MP")
            presionaTecla.presionaTecla(teclas.get("pot_mp", "9"))

        if vuelta in acciones_especiales_int:
            tecla_accion = acciones_especiales_int[vuelta]
            if debug: print(f"[DEBUG] Ejecución de acción especial en vuelta {vuelta} → tecla {tecla_accion}")
            pyautogui.press(tecla_accion)
            time.sleep(tiempos.get("entre_buffs", 1.0))

        #if vuelta == cantidad_ids:
        if "C" == tecla_accion:
            if debug: print(f"[DEBUG] Última vuelta {vuelta} → aplicando buff_largo")
            time.sleep(tiempos.get("buff_largo", 1.6))

    time.sleep(tiempos.get("final_buffs", 3.1))
    if debug: print("[DEBUG] Espera final_buffs completada")

    if esConRM:
        if debug: print("[DEBUG] Finalizando con esConRM = True → cambio de ventana y stop_buff")
    if esConRM:
        if debug: print("[DEBUG] Finalizando con esConRM = True → cambio de ventana y stop_buff")
        presionaTeclas.cambiarVentana()
        time.sleep(tiempos.get("entre_buffs", 1.0))
        #presionaTecla.presionaTecla(teclas.get("stop_buff", "0"), debug)

    if debug: print("[DEBUG] >>> Fin de función darBuff, retornando True")
    return True



def darBuff2():
    config = Config()
    debug = config.debug
    if debug: print("Buff")

    esConRM = config.get("esConRM", False)
    habilidades_config = config.get("habilidades", {})
    tiempos = habilidades_config.get("tiempos", {})
    teclas = habilidades_config.get("teclas", {})
    acciones_especiales = habilidades_config.get("buffs", {})

    if esConRM:
        #presionaTecla.presionaTecla(teclas.get("stop_buff", "0"), debug)
        #time.sleep(tiempos.get("cambiar_ventana_3", 3))
        if volando.volando():
            presionaTeclas.cambiarVentana()
        else:
            return False

    time.sleep(tiempos.get("post_curar", 0.5))

    # Convert keys to integers for comparison
    acciones_especiales_int = {int(k): v for k, v in acciones_especiales.items()}

    for vuelta in range(1, 18):
        with ThreadPoolExecutor(max_workers=2) as executor:
            future_mp = executor.submit(capturaSinMP.capturaSinMP)
            future_noHabilidad = executor.submit(noHabilidad.noHabilidad)

            tiene_sin_mp = future_mp.result()
            tiene_noHabilidad = future_noHabilidad.result()

        if tiene_noHabilidad:
            presionaTeclas.cambiarVentana()
            time.sleep(tiempos.get("entre_buffs", 1.0))
            presionaTecla.presionaTecla(teclas.get("stop_buff", "0"))
            return False

        if tiene_sin_mp:
            presionaTecla.presionaTecla(teclas.get("pot_mp", "9"))

        if vuelta in acciones_especiales_int:
            pyautogui.press(acciones_especiales_int[vuelta])
            time.sleep(tiempos.get("entre_buffs", 1.0))

        if vuelta >= 15:
            time.sleep(tiempos.get("buff_largo", 1.6))

    time.sleep(tiempos.get("final_buffs", 3.1))

    if esConRM:
        presionaTeclas.cambiarVentana()
        time.sleep(tiempos.get("entre_buffs", 1.0))
        #presionaTecla.presionaTecla(teclas.get("stop_buff", "0"), debug)

    return True

def darBuffLocura():
    config = Config()
    debug = config.debug
    if debug: print("darBuffLocura")
    esConRM = config.get("esConRM", False)
    habilidades_config = config.get("habilidades", {})
    tiempos = habilidades_config.get("tiempos", {})
    teclas = habilidades_config.get("teclas", {})

    if esConRM:
        presionaTeclas.cambiarVentana()

    time.sleep(tiempos.get("post_locura", 0.7))

    presionaTecla.presionaTecla(teclas.get("locura", "3"))

    time.sleep(tiempos.get("post_locura", 0.7))

    if esConRM:
        presionaTeclas.cambiarVentana()

    return True

def darBuffCurar():
    config = Config()
    debug = config.debug
    if debug: print("darBuffCurar")
    esConRM = config.get("esConRM", False)
    habilidades_config = config.get("habilidades", {})
    tiempos = habilidades_config.get("tiempos", {})
    teclas = habilidades_config.get("teclas", {})

    if esConRM:
        presionaTeclas.cambiarVentana()

    time.sleep(tiempos.get("post_curar", 0.5))

    presionaTecla.presionaTecla(teclas.get("curar", "1"))

    time.sleep(tiempos.get("post_curar", 0.5))

    if esConRM:
        presionaTeclas.cambiarVentana()

    return True

def darBuffVolar(): 
    config = Config()
    debug = config.debug
    if debug: print("darBuffDetener")
    esConRM = config.get("esConRM", False)
    habilidades_config = config.get("habilidades", {})
    tiempos = habilidades_config.get("tiempos", {})
    teclas = habilidades_config.get("teclas", {})

    if esConRM:
        presionaTeclas.cambiarVentana()

    time.sleep(tiempos.get("post_volar", 0.5))

    presionaTecla.presionaTecla(teclas.get("volar", "0"))

    time.sleep(tiempos.get("post_volar", 0.5))

    if esConRM:
        presionaTeclas.cambiarVentana()

    return True
