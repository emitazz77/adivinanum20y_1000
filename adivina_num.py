# ============================================================
# Mini juego: Adivina el número (entre 20 y 1000)
# - Máximo 20 intentos
# - Pistas al usuario (mayor/menor y nivel de cercanía)
# - Bucle while: se repite hasta acertar o salir voluntariamente
# - Manejo de errores de entrada con try/except
# ============================================================

import random

def calcular_pista(secreto, intento):
    """
    Calcula y devuelve una pista de cercanía en función de la diferencia.
    - Si la diferencia es 0: acertó (no se usa aquí, solo por claridad).
    - Si la diferencia <= 5: '¡muy cerca!'
    - Si la diferencia <= 20: 'cerca'
    - Si la diferencia <= 100: 'algo lejos'
    - Si la diferencia > 100: 'muy lejos'
    """
    diferencia = abs(secreto - intento)
    if diferencia == 0:
        return "¡Acertaste!"
    elif diferencia <= 5:
        return "¡Muy cerca!"
    elif diferencia <= 20:
        return "Cerca."
    elif diferencia <= 100:
        return "Algo lejos."
    else:
        return "Muy lejos."

def juego_adivinar():
    """
    Función principal del juego.
    - Genera un número secreto entre 20 y 1000.
    - Define un máximo de 20 intentos.
    - Pide al usuario intentos en un bucle while.
    - Se puede salir escribiendo 'salir'.
    - Da pistas en cada intento.
    """
    # Generamos el número secreto dentro del rango solicitado [20, 1000]
    secreto = random.randint(20, 1000)

    # Inicializamos el contador de intentos
    intentos = 0

    # Mensaje de bienvenida e instrucciones
    print("=== Juego: Adivina el número ===")
    print("He pensado un número entre 20 y 1000.")
    print("Tienes 20 intentos. Escribe 'salir' para terminar en cualquier momento.")

    # Bucle principal: se repite mientras no se excedan los intentos
    while intentos < 20:
        # Pedimos entrada al usuario
        entrada = input(f"Intento {intentos + 1}/20 - Ingresa un número o 'salir': ").strip().lower()

        # Permitir salida voluntaria: si el usuario escribe 'salir', terminamos el juego
        if entrada == "salir":
            print("Has decidido salir. Gracias por jugar.")
            break

        # Intentamos convertir la entrada a entero con manejo de errores
        try:
            intento = int(entrada)
        except ValueError:
            # Si la entrada no es un número ni 'salir', informamos y continuamos sin consumir intentos extra
            print("Entrada inválida. Debes ingresar un número entero entre 20 y 1000 o 'salir'.")
            continue

        # Validamos que el intento esté dentro del rango permitido
        if intento < 20 or intento > 1000:
            print("Fuera de rango. Ingresa un número entre 20 y 1000.")
            # No consumimos intento por rango inválido (podrías cambiar esta regla si lo deseas)
            continue

        # Incrementamos el contador de intentos solo para entradas válidas
        intentos += 1

        # Si acierta, anunciamos y salimos del bucle
        if intento == secreto:
            print(f"¡Correcto! El número era {secreto}.")
            print(f"Lo lograste en {intentos} intento(s).")
            break

        # Si no acierta, damos pistas:
        # 1) si el número secreto es mayor o menor
        # 2) nivel de cercanía utilizando la función calcular_pista
        direccion = "mayor" if secreto > intento else "menor"
        pista_cercania = calcular_pista(secreto, intento)
        print(f"No es {intento}. El número secreto es {direccion}. {pista_cercania}")

        # Si llegó al límite de intentos sin acertar, revelamos el número y finalizamos
        if intentos == 20:
            print("Has alcanzado el límite de 20 intentos.")
            print(f"El número secreto era: {secreto}")
            break

# Punto de entrada del script
if __name__ == "__main__":
    # Llamamos a la función principal para iniciar el juego
    juego_adivinar()
