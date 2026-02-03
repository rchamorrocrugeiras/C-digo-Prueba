import random

# Colores disponibles
colores = ['R', 'G', 'B', 'Y', 'O', 'P']  # Rojo, Verde, Azul, Amarillo, Naranja, Púrpura

# Generar código secreto (permitiendo repetidos, como en Mastermind clásico)
codigo = random.choices(colores, k=4)

print("¡Bienvenido a Mastermind!")
print("Colores disponibles: R, G, B, Y, O, P")
print("Adivina el código de 4 colores. Ejemplo: RGBY")
print("Escribe 'SALIR' para terminar el juego.")

intentos = 0

while True:
    intento = input("Introduce tu intento: ").upper()

    if intento == "SALIR":
        print(f"El código era: {''.join(codigo)}")
        break

    if len(intento) != 4 or any(c not in colores for c in intento):
        print("Entrada inválida. Debe ser 4 letras de los colores disponibles.")
        continue

    intentos += 1

    # Aciertos en posición correcta
    aciertos_pos = sum(c1 == c2 for c1, c2 in zip(codigo, intento))

    # Aciertos de color (sin contar los de posición)
    aciertos_color = 0
    for c in colores:
        aciertos_color += min(codigo.count(c), intento.count(c))
    aciertos_color -= aciertos_pos

    print(f"Aciertos en posición: {aciertos_pos}, Aciertos de color: {aciertos_color}")

    if aciertos_pos == 4:
        print(f"¡Felicidades! Has adivinado el código en {intentos} intentos 🎉")
        break
