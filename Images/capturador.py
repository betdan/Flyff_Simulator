import cv2
import numpy as np
import pyautogui
import time
from concurrent.futures import ThreadPoolExecutor

def capturador():
    """
    Captura una región de la pantalla, aplica máscaras de color en paralelo
    y guarda las imágenes resultantes para depuración.
    - Tarea 1: Aísla los colores rojos (los convierte a blanco sobre fondo negro).
    - Tarea 2: Aísla los colores amarillos (los convierte a blanco sobre fondo negro).
    """
    print("Iniciando capturador de prueba...")
    start_total = time.time()

    screen_width, screen_height = pyautogui.size()
    
    # Define la región de captura (92% del ancho, 55% del alto, desde la parte superior)
    width_captura = int(screen_width * 0.92)
    height_captura = int(screen_height * 0.55)
    x_inicio, y_inicio = 0, 50
    region = (x_inicio, y_inicio, width_captura, height_captura)

    # Captura la pantalla y la convierte a formatos de OpenCV
    screen = np.array(pyautogui.screenshot(region=region))
    screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    # Define los rangos de colores para las máscaras en formato HSV
    bajo_rojo1, alto_rojo1 = np.array([0, 50, 50]), np.array([10, 255, 255])
    bajo_rojo2, alto_rojo2 = np.array([170, 50, 50]), np.array([255, 255, 255])
    bajo_amarillo, alto_amarillo = np.array([22, 85, 85]), np.array([30, 255, 255])
    bajo_verde, alto_verde = np.array([40, 40, 40]), np.array([80, 255, 255]) 
    bajo_marron, alto_marron = np.array([10, 100, 20]), np.array([20, 255, 200])

    mascara_roja = cv2.bitwise_or(
        cv2.inRange(screen_hsv, bajo_rojo1, alto_rojo1),
        cv2.inRange(screen_hsv, bajo_rojo2, alto_rojo2)
    )
    mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)
    mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)
    mascara_marron = cv2.inRange(screen_hsv, bajo_marron, alto_marron)

    def tarea1():
        """Procesa y guarda la máscara para el color rojo."""
        start = time.time()
        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_marron > 0] = [0, 0, 0]      # Marrón -> Negro
        img_mod[mascara_verde > 0] = [0, 0, 0]       # Verde -> Negro
        img_mod[mascara_amarilla > 0] = [0, 0, 0]    # Amarillo -> Negro
        img_mod[mascara_roja > 0] = [255, 255, 255]  # Rojo -> Blanco
        ruta_salida = "Images\\Debug\\mascara_rojos.png"
        cv2.imwrite(ruta_salida, img_mod)
        end = time.time()
        print(f"Tarea 1 (Rojos) completada en {end - start:.2f}s. Guardada en: {ruta_salida}")

    def tarea2():
        """Procesa y guarda la máscara para el color amarillo."""
        start = time.time()
        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_amarilla > 0] = [255, 255, 255] # Amarillo -> Blanco
        ruta_salida = "Images\\Debug\\mascara_amarillos.png"
        cv2.imwrite(ruta_salida, img_mod)
        end = time.time()
        print(f"Tarea 2 (Amarillos) completada en {end - start:.2f}s. Guardada en: {ruta_salida}")
        
    # Ejecutar las tareas de procesamiento de máscaras en paralelo
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(tarea1)
        executor.submit(tarea2)
    
    print(f"Capturador finalizado. Tiempo total: {time.time() - start_total:.2f}s")
    
if __name__ == "__main__":
    capturador()