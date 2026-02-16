import pygetwindow as gw
import pyautogui
import cv2
import numpy as np

from PIL import ImageGrab


from utils.config import Config

def modificaImagen():
    config = Config()
    debug = config.debug
    img_screenshot = config["folder_images"] + config["images"]["img_screenshot"]
    img_screenshot_upd = config["folder_images"] + config["images"]["img_screenshot_upd"]

    try: 
        if debug: print("<<<< Función: modificaImagen >>>>")
        if debug: print("Parametros: img_screenshot[" + img_screenshot + "], " + "img_screenshot_upd[" + img_screenshot_upd + "]")

        # Cargar la imagen en la que deseas cambiar los píxeles rojos a amarillo
        imagen = cv2.imread(img_screenshot)

        # Convertir la imagen a espacio de color HSV
        imagen_hsv = cv2.cvtColor(imagen, cv2.COLOR_BGR2HSV)

        # Definir un rango para el color rojo en HSV
        bajo = np.array([0, 140, 140])
        alto = np.array([5, 255, 255])

        # Crear una máscara que detecte los píxeles rojos en el rango definido
        mascara_roja = cv2.inRange(imagen_hsv, bajo, alto)

        # Cambiar los píxeles rojos a amarillo en la imagen original
        imagen[mascara_roja > 0] = [0, 255, 255]  # Amarillo en BGR

        # cv2.imshow('Imagen Original', cv2.imread(img_screen))
        # cv2.waitKey(0)
        # cv2.imshow('Imagen Modificada', imagen)
        # cv2.waitKey(0)

        # Guardar la imagen modificada
        cv2.imwrite(img_screenshot_upd, imagen)

        return True
    except Exception as e:
        if debug:
            print("Error en modificaImagen:", e)
        return False