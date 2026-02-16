import time
from datetime import datetime, timedelta
import random
import numpy as np
import pyautogui
import cv2

from Pantalla import seleccionaVentana
from Analizar import (
    captura, capturaMuerte, capturaVida, capturaDesconectado,
    capturaStatus, capturaPartner, capturaSinMP, capturaDiferencia, seleccionMob, volando, capturaMensaje
)
from Movimientos import (
    darBuff, darBuffAcrobat, ataqueConBuff, 
    presionaTeclas, presionaTecla, esperar
)
from Movimientos.movement_manager import movement_manager as mov
from Notificador import enviar_correo
from utils.config import Config
from utils.utils import imprimir_hora, gestionar_buffs, detener_ciclo

# ---------- Ciclo principal ----------
def ciclo_de_ataque():
    config = Config()
    debug = config.debug
    cont_rota = 0
    tiempo_caminar = 2
    hora_mensaje = hora_actual = hora_buff = hora_locura = hora_detener = hora_locura2 = datetime.now()
    alternador = useCura = selRojo = False

    while True:
        useCura = False
        imprimir_hora("Iniciando nuevo ciclo de acciones.", debug)

        hora_detener, isTrue = detener_ciclo(hora_actual, hora_detener)
        hora_actual = datetime.now()
        if isTrue:
            break

        if not capturaVida.capturaVida():
            useCura = True
            presionaTecla.presionaTecla("1")

        if not capturaStatus.capturaStatus():
            presionaTecla.presionaTecla("t")

        if not useCura:
            hora_buff, hora_locura, hora_locura2 = gestionar_buffs(hora_actual, hora_buff, hora_locura, hora_locura2)

        if capturaMensaje.capturaMensaje():
            print("Llegó un mensaje")
            if (hora_actual - hora_mensaje).total_seconds() > 300:
                hora_mensaje = datetime.now()
                enviar_correo.enviar_correo(
                        remitente = config["correo"]["remitente"],
                        password = config["correo"]["key"],
                        destinatario = config["correo"]["destinatario"],
                        asunto = f"Llego un mensaje | {datetime.now():%Y-%m-%d %H:%M:%S}",
                        cuerpo = "Llego un mensaje."
                )

        if capturaMuerte.capturaMuerte():
            print("Está muerto")
            enviar_correo.enviar_correo(
                        remitente = config["correo"]["remitente"],
                        password = config["correo"]["key"],
                        destinatario = config["correo"]["destinatario"],
                        asunto = f"Ha caido | {datetime.now():%Y-%m-%d %H:%M:%S}",
                        cuerpo = "Ha caido el compañero."
                    )
            imprimir_hora("Personaje muerto, finalizando script.", True)
            break

        #if capturaDesconectado.capturaDesconectado():
        #    print("Está desconectado")
        #    enviar_correo.enviar_correo(
        #                remitente = config["correo"]["remitente"],
        #                password = config["correo"]["key"],
        #                destinatario = config["correo"]["destinatario"],
        #                asunto = f"Está desconectado | {datetime.now():%Y-%m-%d %H:%M:%S}",
        #                cuerpo = "Está desconectado el compañero."
        #            )
        #    imprimir_hora("Personaje desconectado, finalizando script.", True)
        #    break
        
        ataco, selRojo = captura.captura(alternador=alternador, selRojo=selRojo)
        
        if ataco:
            cont_rota = 0
            tiempo_caminar = 0
            imprimir_hora("Ataque ejecutado con éxito.", debug)
            alternador = True
        else:
            cont_rota += 1
            #if not alternador: mov.rota(debug)
            if not alternador: mov.rotaMouse()
            alternador = False
            imprimir_hora(f"No se encontraron mobs para atacar. Rotando (intento {cont_rota}).", debug)

            if cont_rota == 4:
                cont_rota = 0
                tiempo_caminar += 1
                #if tiempo_caminar > 7:
                #    if capturaDiferencia.detectar_diferencias_por_movimiento():
                #        if seleccionMob.seleccionMob():
                #            presionaTecla.presionaTecla("3")
                #            tiempo_caminar = 0
                if tiempo_caminar == 15:
                    enviar_correo.enviar_correo(
                        remitente=config["correo"]["remitente"],
                        password=config["correo"]["key"],
                        destinatario=config["correo"]["destinatario"],
                        asunto = f"No hay mobs | {datetime.now():%Y-%m-%d %H:%M:%S}",
                        cuerpo="No hay mobs en el tiempo establecido."
                    )

                if tiempo_caminar > 50:
                #    presionaTecla.presionaTecla("0", debug)
                #    #darBuff.darBuffVolar(config, debug)
                #    #presionaTecla.presionaTecla("9", debug)
                #    tiempo_extra = random.randint(120, 200)
                #    print(f"Va a esperar, sin mobs [{tiempo_extra / 60:.2f} min] - {hora_actual:%H:%M:%S} -> {(hora_actual + timedelta(seconds=tiempo_extra)):%H:%M:%S}")
                #    esperar.esperar(tiempo_extra, debug)
                #    print(f"Reactivando")
                #    presionaTecla.presionaTecla("0", debug)
                #    #darBuff.darBuffVolar(config, debug)
                    tiempo_caminar = 0

# ---------- Main ----------
def main():
    try:
        config = Config()
        
        debug = config.debug

        imprimir_hora("Iniciando Flyff Simulator", True)

        if not seleccionaVentana.seleccionaVentana():
            print("[ERROR] No se pudo seleccionar la ventana del juego. Finalizando.")
            return

        imprimir_hora("Ventana del juego seleccionada. Iniciando ciclo de ataque...", True)

        if capturaPartner.capturaPartner():
            imprimir_hora("Partner detectado, cerrando su ventana.", debug)
            presionaTecla.presionaTecla("esc")

        imprimir_hora(f"Configuración de personaje tipo: {config.get('type', 'default')}", debug)

        darBuff.darBuff()
        darBuff.darBuffLocura()
        darBuffAcrobat.darBuffAcrobat()

        ciclo_de_ataque()

        imprimir_hora("Ciclo de ataque finalizado.", True)

    except KeyboardInterrupt:
        print("\nMovimiento detenido por el usuario.")
        imprimir_hora("Hora de finalización por interrupción", True)

if __name__ == "__main__":
    main()
