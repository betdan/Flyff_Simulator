Flyff Simulator – Automatización Inteligente en Python



Flyff Simulator es una herramienta de automatización desarrollada en Python que simula comportamientos estratégicos dentro del juego Flyff mediante análisis visual en tiempo real y ejecución automatizada de acciones.



El sistema utiliza:



🧠 Visión por computadora (OpenCV) para detectar enemigos, obstáculos y estados del personaje.



📸 Captura optimizada de pantalla con MSS para análisis rápido de regiones específicas.



🎯 Detección por patrones y segmentación por color (HSV) para identificar mobs, jugadores y eventos especiales.



⚡ Multithreading para ejecutar tareas paralelas como:



Curación automática



Detección de obstáculos



Identificación de otros jugadores



Detección de mobs rojos prioritarios



🎮 Simulación de entradas de teclado y mouse (PyAutoGUI) para ejecutar ataques, habilidades y movimientos.



El sistema está diseñado con una arquitectura modular que separa:



Lógica de combate



Análisis visual



Gestión de movimiento



Configuración dinámica



Manejo de eventos concurrentes



Además, incorpora:



🔎 Modo debug configurable



📁 Generación de imágenes para análisis de detección



⏱️ Control de ciclos de ataque con timeout preventivo



⚙️ Configuración externa mediante archivo de parámetros



🎯 Objetivo del Proyecto



Automatizar comportamientos complejos de combate y reacción en tiempo real, reduciendo intervención manual y optimizando eficiencia dentro del entorno del juego.

