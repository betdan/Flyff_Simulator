import cv2
import numpy as np

from utils.config import Config

def buscar_patron(screen, x_inicio, y_inicio, rango):
    """
    Busca patrones de mobs normales (no rojos) en una imagen pre-procesada.
    """
    config = Config()
    debug = config["debug"]
    if debug: print(">> Iniciando buscar_patron (mobs normales)")

    images_mobs = config["images"]["images_mobs"]
    images_mobs_activos = {k: v for k, v in images_mobs.items() if v["Estado"]}

    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)
    ubicaciones_con_info = []

    for Nombre, detalles in images_mobs_activos.items():
        img_mob_path = config["folder_images"] + config["folder_images_mob"] + detalles["Nombre"]
        if debug: print(f"  - Buscando mob: {Nombre} en {img_mob_path}")

        try:
            template = cv2.imread(img_mob_path, cv2.IMREAD_GRAYSCALE)
            if template is None:
                print(f"[ERROR] No se pudo cargar la imagen de la plantilla: {img_mob_path}")
                continue

            res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
            loc = np.where(res >= rango)

            for pt_x, pt_y in zip(*loc[::-1]):
                real_x = pt_x + x_inicio
                real_y = pt_y + y_inicio

                if not any(abs(ubicacion[1] - real_y) <= 10 for ubicacion in ubicaciones_con_info):
                    ubicaciones_con_info.append((real_x, real_y, img_mob_path, detalles["X"], detalles["Y"], template))

        except Exception as e:
            print(f"[ERROR] Excepción al procesar {img_mob_path}: {e}")
    return ubicaciones_con_info

def buscar_patron_rojos(screen, x_inicio, y_inicio, rango):
    config = Config()
    debug = config["debug"]
    images_mobs_rojos = config["images"]["images_mobs_rojos"]
    images_mobs_rojos_activos = {k: v for k, v in images_mobs_rojos.items() if v["Estado"]}

    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    if debug: cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "screenshot_buscar_patron_rojos_masked.png",screen_gray)

    ubicaciones_con_info = []

    for Nombre, detalles in images_mobs_rojos_activos.items():
        img_mob_path = config["folder_images"] + config["folder_images_mob_rojos"] + detalles["Nombre"]
        if debug: print("img_mob_path:", img_mob_path)

        try:
            template = cv2.imread(img_mob_path, cv2.IMREAD_GRAYSCALE)
            if template is None:
                print("Error al cargar imagen:", img_mob_path)
                continue

            res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
            if debug: print("Valores mínimos y máximos de res:", res.min(), res.max())
            if debug: print("Posiciones mayores o iguales al rango:", np.where(res >= rango))

            loc = np.where(res >= rango)

            for pt_x, pt_y in zip(*loc[::-1]):
                real_x = pt_x + x_inicio
                real_y = pt_y + y_inicio

                if any(abs(ubicacion[1] - real_y) <= 10 for ubicacion in ubicaciones_con_info):
                    continue

                ubicaciones_con_info.append(
                    (real_x, real_y, img_mob_path, detalles["X"], detalles["Y"], template)
                )

        except Exception as e:
            print("Error al procesar:", img_mob_path, e)

    return ubicaciones_con_info

if __name__ == '__main__':
    import json
    print("Probando funciones de búsqueda de patrones...")
    # Para probar este módulo, necesitarías un archivo de configuración
    # y una imagen de pantalla guardada.
    # with open('../config.json') as f:
    #     config = json.load(f)
    
    # screen_test = cv2.imread(config["folder_images"] + "test_image.png")
    # if screen_test is not None:
    #     ubicaciones = buscar_patron_rojos(screen_test, config, 0, 0, 0.8)
    #     print(f"Ubicaciones de mobs rojos encontradas: {len(ubicaciones)}")
