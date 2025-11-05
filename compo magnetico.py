import matplotlib.pyplot as plt
import numpy as np
print("Hola, este es un script para simular un campo magnético con líneas de flujo.")

# --- Definir el espacio ---
x = np.linspace(-5, 5, 40)
y = np.linspace(-5, 5, 40)
X, Y = np.meshgrid(x, y)

polo1 = np.array([-2, 0])  # Posición del polo norte (fuente)
polo2 = np.array([2, 0])   # Posición del polo sur (sumidero)

# --- Función para calcular el campo magnético ---
# La función está diseñada para trabajar con arrays (X, Y)


def campo_magnetico(X, Y):
    Bx, By = np.zeros_like(X), np.zeros_like(Y)

    # Campo del Polo Norte (+)
    dx1, dy1 = X - polo1[0], Y - polo1[1]
    r1_2 = dx1**2 + dy1**2 + 1e-9  # Evitar división por cero
    Bx += dx1 / r1_2
    By += dy1 / r1_2

    # Campo del Polo Sur (-)
    dx2, dy2 = X - polo2[0], Y - polo2[1]
    r2_2 = dx2**2 + dy2**2 + 1e-9  # Evitar división por cero
    # Se resta porque es el polo sur (sumidero)
    Bx -= dx2 / r2_2
    By -= dy2 / r2_2

    return Bx, By


# --- Calcular el campo magnético de forma vectorizada ---
Bx, By = campo_magnetico(X, Y)

# --- Graficar las líneas de flujo del campo magnético ---
plt.figure(figsize=(6, 6))

# Usar streamplot para dibujar las líneas de flujo
# np.hypot(Bx, By) calcula la magnitud del campo B
strm = plt.streamplot(x, y, Bx, By,
                      # Color basado en la magnitud (intensidad)
                      color=np.hypot(Bx, By),
                      cmap="plasma",
                      density=2,
                      linewidth=1)

# Dibujar los polos
plt.scatter(*polo1, color="red", s=100,
            label="Polo Norte (+)", zorder=5)  # Polo norte
plt.scatter(*polo2, color="blue", s=100,
            label="Polo Sur (-)", zorder=5)   # Polo sur

# Etiquetas y Estilo
plt.colorbar(strm.lines, label="Intensidad del Campo Magnético (Arbitraria)")
plt.legend(loc="upper right")
plt.axis("equal")  # Asegura que la escala de los ejes sea la misma
plt.xlabel("Eje X")
plt.ylabel("Eje Y")
plt.title("Líneas de Flujo de un Campo Magnético (Dipolo)", fontsize=14)
# plt.axis("off") # Puedes comentarla para ver los ejes

plt.show()

