# corxon dibujado
# corazón dibujado (Código corregido)

import turtle

# --- Configuración inicial ---
turtle.speed(0)  # 0 es la velocidad más rápida (para que dibuje rápido)
turtle.bgcolor("black")
turtle.pensize(3)
turtle.color("red", "pink")  # Color del borde y del relleno
turtle.hideturtle()  # Esconder la tortuga para un mejor acabado

# --- Función para dibujar la curva del corazón ---
# Dibuja la parte curva superior del corazón.


def dibujar_curva_superior():
    # El rango y el ángulo definen la forma del arco.
    # 200 pasos y un giro de 1 grado en cada paso es un buen arco.
    for i in range(200):
        turtle.right(1)
        turtle.forward(1)


# --- Dibujo del corazón ---
turtle.begin_fill()

# 1. Mover a la posición inicial
turtle.left(140)

# 2. Dibujar el primer lado recto (parte inferior izquierda)
turtle.forward(111.65)

# 3. Dibujar la primera curva superior
dibujar_curva_superior()

# 4. Ajustar el ángulo para la segunda curva
# Girar a la derecha para apuntar al inicio de la segunda curva
turtle.left(120)

# 5. Dibujar la segunda curva superior
dibujar_curva_superior()

# 6. Dibujar el segundo lado recto (parte inferior derecha)
turtle.forward(111.65)

turtle.end_fill()

turtle.done()
