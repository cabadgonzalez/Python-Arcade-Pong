# ---------------------------------------------------- JUEGOS ARCADE PONG EN PYTHON ----------------------------------------------------

# Importacion de los módulos:
#   - Turtle para los gráficos. 
#   - Time para controlar la velocidad
import turtle
import time


# ---------------------------------------------------- VENTANA DE JUEGO ----------------------------------------------------
# Crea la ventana principal de juego
wn = turtle.Screen()

# Título de la ventana
wn.title("Pong Clásico")

# Fondo negro
wn.bgcolor("black")

# Dimensiones de la ventana
wn.setup(width=800, height=600)

# Desactiva las actualizaciones automáticas de la pantalla
wn.tracer(0)


# ---------------------------------------------------- VARIABLES DE PUNTUACIÓN ----------------------------------------------------
# Puntuación del Jugador A
score_a = 0

# Puntuación del Jugador B
score_b = 0


# ---------------------------------------------------- CONFIGURACIÓN JUGARDOR A ----------------------------------------------------
# Creación del objeto pala del Jugador A
paddle_a = turtle.Turtle()

# Velocidad máxima de animación
paddle_a.speed(0)  

# Forma cuadrada y Color Blanco
paddle_a.shape("square")  
paddle_a.color("white")

# Redimensionado de la pala (20px * 5 = 100px de alto) evitando dejar rastro al desplazarse
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup()

# Posición inicial a la izquierda
paddle_a.goto(-350, 0)  


# ---------------------------------------------------- CONFIGURACIÓN JUGARDOR B ----------------------------------------------------
# Creación del objeto pala del Jugador B
paddle_b = turtle.Turtle()

# Velocidad máxima de animación
paddle_b.speed(0)  

# Forma cuadrada y Color Rojo
paddle_b.shape("square")  
paddle_b.color("red")

# Redimensionado de la pala (20px * 5 = 100px de alto) evitando dejar rastro al desplazarse
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()

# Posición inicial a la derecha
paddle_b.goto(350, 0)  


# ---------------------------------------------------- CONFIGURACIÓN DE LA PELOTA ----------------------------------------------------
# Creación del objeto pelota
ball = turtle.Turtle()

# Velocidad inicial de la pelota
ball.speed(0)

# Forma redonda y Color Amarillo
ball.shape("circle")
ball.color("yellow")

# Eliminamos los rastros del movimiento de la pelota
ball.penup()

# Posición inicial en el centro
ball.goto(0, 0)

# Velocidad y dirección inicial en X
ball.dx = 0.1

# Velocidad y dirección inicial en Y
ball.dy = 0.1


# ---------------------------------------------------- CONFIGURACIÓN DEL MARCADOR ----------------------------------------------------
# Creación del objeto marcador
pen = turtle.Turtle()

# Velocidad máxima de dibujo y configuración del texto
pen.speed(0)                                 
pen.color("white")

# Evita trazar líneas
pen.penup()

# Oculta la tortuga
pen.hideturtle()    

# Escribe la posición y el marcador inicial
pen.goto(0, 260)
pen.write("Jugador A: 0  Jugador B: 0", align="center", font=("Courier", 18, "bold"))


# ---------------------------------------------------- CONFIGURACIÓN DEL MOVIMIENTO JUGADOR A ----------------------------------------------------
# Movimiento de la paleta del jugador A hacia arriba
def paddle_a_up():
    # Obtiene la coordenada Y actual
    y = paddle_a.ycor()
    # Limitación de movimiento para que la pala no salga o exceda los bordes configurados
    if y < 250:
        paddle_a.sety(y + 20)

# Movimiento de la paleta del jugador A hacia abajo
def paddle_a_down():
    # Obtiene la coordenada Y actual
    y = paddle_a.ycor()
    # Limitación de movimiento para que la pala no salga o exceda los bordes configurados
    if y > -250:
        paddle_a.sety(y - 20)


# ---------------------------------------------------- CONFIGURACIÓN DEL MOVIMIENTO JUGADOR B ----------------------------------------------------
# Movimiento de la paleta del jugador B hacia arriba
def paddle_b_up():
    # Obtiene la coordenada Y actual
    y = paddle_b.ycor()
    # Limitación de movimiento para que la pala no salga o exceda los bordes configurados
    if y < 250:
        paddle_b.sety(y + 20)

# Movimiento de la paleta del jugador B hacia abajo
def paddle_b_down():
    # Obtiene la coordenada Y actual
    y = paddle_b.ycor()
    # Limitación de movimiento para que la pala no salga o exceda los bordes configurados
    if y > -250:
        paddle_b.sety(y - 20)

# ---------------------------------------------------- ASIGNACIÓN DE TECLAS DE CONTROL ----------------------------------------------------
# Ponemos la ventana del juego a la escucha de eventos de teclado
wn.listen()

# Configuración de la teclas para el jugador A
wn.onkeypress(paddle_a_up, "w")              
wn.onkeypress(paddle_a_down, "s")

# Configuración de la teclas para el jugador B
wn.onkeypress(paddle_b_up, "Up")             
wn.onkeypress(paddle_b_down, "Down")

# ---------------------------------------------------- BUCLE PRINCIPAL DEL JUEGO ----------------------------------------------------
print("¡Juego de Pong iniciado! Cierra la ventana para salir.")

# BUCLE PRINCIPAL DEL JUEGO -- INFINITO HASTA QUE SE CIERRE LA VENTANA
