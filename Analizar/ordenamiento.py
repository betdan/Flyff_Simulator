import numpy as np

def ordenar_por_distancia(puntos, centro_x, centro_y):
    """
    Ordena una lista de puntos basándose en su distancia euclidiana
    real a un punto central. El más cercano primero.
    """
    # La función de ordenamiento usa una lambda para calcular la distancia real (raíz cuadrada)
    # para cada punto 'p' y la usa como clave de ordenamiento.
    # p[0] es la coordenada x, p[1] es la coordenada y del mob detectado.
    return sorted(puntos, key=lambda p: ((p[0] - centro_x)**2 + (p[1] - centro_y)**2)**0.5)

def ordernar_distancia_euclidiana_simple(puntos, centro_x, centro_y):
    """
    Ordena una lista de puntos basándose en su distancia euclidiana
    al punto central (centro_x, centro_y). Devuelve el más cercano primero.
    """
    return sorted(puntos, key=lambda p: ((p[0] - centro_x)**2 + (p[1] - centro_y)**2)**0.5)

def ordenar_en_espiral_old(puntos, centro_x, centro_y, k=0.5):
    puntos_polares = []
    for p in puntos:
        dx = p[0] - centro_x
        dy = centro_y - p[1]
        distancia = (dx**2 + dy**2)**0.5
        angulo = (np.arctan2(dy, dx) + 2*np.pi) % (2*np.pi)
        clave = distancia + k * angulo
        puntos_polares.append((clave, p))
    return [p[1] for p in sorted(puntos_polares, key=lambda x: x[0])]


def ordenar_en_espiral_1(puntos, centro_x, centro_y, k=50):
    puntos_polares = []
    for p in puntos:
        dx = p[0] - centro_x
        dy = p[1] - centro_y   # eje Y normal
        distancia = (dx**2 + dy**2)**0.2
        angulo = (np.arctan2(dy, dx) + 2*np.pi) % (2*np.pi)

        # clave que mezcla distancia y ángulo -> espiral
        clave = distancia + k * angulo
        puntos_polares.append((clave, p))

    # ordenar por clave y devolver solo puntos
    return [p[1] for p in sorted(puntos_polares, key=lambda x: x[0])]

def filtrar_ubicaciones(ubicaciones, screen_w, screen_h, lado="centro", margen=50):
    """
    Filtra ubicaciones en un rango definido:
    - Solo parte inferior (desde la mitad vertical hacia abajo).
    - Solo un lado (izquierda, derecha o ambos).
    - Con distancia mínima al centro.
    """
    centro_x, centro_y = screen_w // 2, screen_h // 2
    filtradas = []

    for (x, y) in ubicaciones:
        # 1. Solo desde el centro hacia abajo
        if y < centro_y:
            continue  

        # 2. Filtrar por lado
        if lado == "izquierda" and x > centro_x:
            continue
        elif lado == "derecha" and x < centro_x:
            continue

        # 3. Distancia mínima desde el centro
        dist = np.sqrt((x - centro_x)**2 + (y - centro_y)**2)
        if dist < margen:
            continue

        filtradas.append((x, y))

    return filtradas

def ordenar_ubicaciones(detecciones):
    """
    Ordena las detecciones según una cuadrícula personalizada.
    Primero el cuadro 5, luego 4, luego 6, luego 2.
    Dentro de cada cuadro: de abajo hacia arriba (Y ascendente)
    y luego por cercanía horizontal al centro del cuadro.
    """

    # --- Definición flexible de cuadros (puedes cambiar esto) ---
    cuadros = {
        1: ((0, 639), (0, 359)),
        2: ((640, 1279), (0, 359)),
        3: ((1280, 1919), (0, 359)),
        4: ((0, 639), (360, 719)),
        5: ((640, 1439), (360, 899)),
        6: ((1440, 1919), (360, 719)),
        7: ((0, 639), (720, 1079)),
        8: ((640, 1279), (900, 1079)),
        9: ((1280, 1919), (720, 1079)),
    }

    # --- Asigna detecciones a cuadros ---
    detecciones_por_cuadro = {i: [] for i in cuadros.keys()}
    for d in detecciones:
        x, y = d[0], d[1]
        for num, ((x_min, x_max), (y_min, y_max)) in cuadros.items():
            if x_min <= x <= x_max and y_min <= y <= y_max:
                detecciones_por_cuadro[num].append(d)
                break

    # --- Orden interno dentro de cada cuadro ---
    def ordenar_dentro_cuadro(detecciones_cuadro, num_cuadro):
        (x_min, x_max), _ = cuadros[num_cuadro]
        x_centro = (x_min + x_max) / 2
        return sorted(detecciones_cuadro, key=lambda d: (d[1], abs(d[0] - x_centro)))

    # --- Orden de prioridad de cuadros ---
    orden_cuadros = [5, 4, 6, 2]

    resultado_final = []
    for cuadro in orden_cuadros:
        ordenadas = ordenar_dentro_cuadro(detecciones_por_cuadro[cuadro], cuadro)
        resultado_final.extend(ordenadas)

    return resultado_final

if __name__ == '__main__':
    # Ejemplo de cómo probar las funciones de este módulo
    print("Probando funciones de ordenamiento...")
    puntos_prueba = [(700, 400), (650, 450), (1500, 400), (100, 600), (800, 800)]
    print(f"Puntos originales: {puntos_prueba}")

    ordenados_cuadricula = ordenar_ubicaciones(puntos_prueba)
    print(f"Puntos ordenados por cuadrícula: {ordenados_cuadricula}")

    centro_x_test, centro_y_test = 960, 540
    ordenados_distancia = ordenar_por_distancia(puntos_prueba, centro_x_test, centro_y_test)
    print(f"Puntos ordenados por distancia al centro ({centro_x_test}, {centro_y_test}): {ordenados_distancia}")