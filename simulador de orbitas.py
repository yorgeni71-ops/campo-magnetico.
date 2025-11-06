# simulador de orbitas caoticas.

import numpy as np
import matplotlib.pyplot as plt
import time

# --- Configuración Inicial ---

# Activar el modo interactivo de Matplotlib (para actualizar la figura sin cerrarla)
plt.ion()

# 1. Creamos la figura (fig) y los ejes (ax) en un solo paso
# El tamaño se define con figsize=(ancho, alto) en pulgadas
fig, ax = plt.subplots(figsize=(7, 7))

# 2. Establecer el color de fondo del ÁREA DE PLOTEO (axes) a negro
ax.set_facecolor("black")

# Definición de parámetros
n_puntos = 200  # Número de puntos en cada órbita
t = np.linspace(0, 20, n_puntos)  # Eje de tiempo para las funciones seno
n_orbitas = 5  # Número de órbitas a dibujar simultáneamente
# Generamos 5 colores distintos del mapa de color 'plasma'
colors = plt.cm.plasma(np.linspace(0, 1, n_orbitas))

# --- Bucle de Animación ---

# El bucle controla el paso del tiempo de la animación
for i in range(200):  # El bucle se repite 200 veces
    # 1. Limpiamos el gráfico en cada iteración para redibujar las órbitas
    # Esto elimina todas las líneas del plot anterior
    ax.clear()

    # 2. Volvemos a aplicar las configuraciones de la ventana (necesario tras ax.clear())
    ax.set_facecolor("black")  # Fondo negro
    ax.set_xlim(-2, 2)       # Límites X
    ax.set_ylim(-2, 2)       # Límites Y

    # 3. Dibujamos las órbitas
    for j, c in enumerate(colors):
        # Ecuaciones armónicas simples que crean patrones de Lissajous modificados
        # El parámetro 'j' y el incremento de 'i' introducen el "caos" (variación)
        # 1 + 0.1 * j: Variación en la frecuencia X
        # 2 + 0.2 * j: Variación en la frecuencia Y
        # i * 0.1 y i * 0.15: Desplazamiento de fase gradual (animación del movimiento)
        x = np.sin(t * (1 + 0.1 * j) + i * 0.1)
        y = np.sin(t * (2 + 0.2 * j) + i * 0.15)

        # Dibujar la línea de la órbita (color=c, ancho de línea=1, transparencia=0.7)
        # Corregido: Matplotlib usa 'color', no 'colors'
        ax.plot(x, y, color=c, lw=1.5, alpha=0.8)

    # 4. Establecer el título del gráfico
    # Usamos 'ax.set_title' para que el color y el tamaño se apliquen al título
    ax.set_title("Órbitas Armónicas Caóticas", color="white", fontsize=14)

    # 5. Deshabilitamos los ejes y los ticks para que el gráfico sea solo visual
    ax.set_xticks([])
    ax.set_yticks([])

    # 6. Actualizar la figura y esperar 0.05 segundos
    fig.canvas.draw()
    plt.pause(0.05)

# --- Finalización ---

# Desactivar el modo interactivo
plt.ioff()
# Mostrar la figura final (solo se ejecuta si el script se corre fuera de un entorno interactivo como Jupyter)
plt.show()
