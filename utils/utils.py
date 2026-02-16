
import time
from datetime import datetime
from Movimientos import darBuff, darBuffAcrobat, presionaTecla, presionaTeclas
from Notificador import enviar_correo
from utils.config import Config

def imprimir_hora(mensaje, force=False):
    """Imprime un mensaje con la hora actual si el modo debug está activado o si se fuerza."""
    config = Config()
    debug = config.debug
    if debug or force:
        print(f"[{datetime.now():%H:%M:%S}] {mensaje}")

def gestionar_buffs(hora_actual, hora_buff, hora_locura, hora_locura2):
    """Gestiona el lanzamiento de buffs según los temporizadores."""
    
    if (hora_actual - hora_buff).total_seconds() > 580:
        imprimir_hora("Activando buffs generales.")
        if darBuff.darBuff():
            hora_buff = datetime.now()

    if (hora_actual - hora_locura).total_seconds() > 480:
        imprimir_hora("Activando buff de acróbata.")
        darBuffAcrobat.darBuffAcrobat()
        hora_locura = datetime.now()

    if (hora_actual - hora_locura2).total_seconds() > 60:
        imprimir_hora("Activando buff de locura.")
        darBuff.darBuffLocura()
        hora_locura2 = datetime.now()

    return hora_buff, hora_locura, hora_locura2

def detener_ciclo(hora_actual, hora_detener):
    """Verifica si debe detenerse el ciclo de ataque para una pausa."""
    config = Config()
    debug = config.debug

    if (hora_actual - hora_detener).total_seconds() > 5500:
        print("="*20 + " FINALIZANDO RONDA " + "="*20)
        presionaTecla.presionaTecla("0")
        time.sleep(2)
        
        esConRM = config.get("esConRM", False)
        if esConRM:
            presionaTeclas.cambiarVentana()
            presionaTecla.presionaTecla("0")
            time.sleep(2)
            
        enviar_correo.enviar_correo(
            remitente=config["correo"]["remitente"],
            password=config["correo"]["key"],
            destinatario=config["correo"]["destinatario"],
            asunto=f"Finaliza ronda | {datetime.now():%Y-%m-%d %H:%M:%S}",
            cuerpo="Se ha completado una ronda de farmeo."
        )
        imprimir_hora("Hora de finalización de ronda", True)
        return hora_detener, True
    return hora_detener, False

