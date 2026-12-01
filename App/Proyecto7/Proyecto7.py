import random

def elegir_palabra(*palabras):
    return random.choice(palabras).lower()

def mostrar_tablero(palabra_secreta, letras_acertadas):
    tablero = []
    for letra in palabra_secreta:
        if letra in letras_acertadas:
            tablero.append(letra)
        else:
            tablero.append("_")
    return " ".join(tablero)

def pedir_letra(letras_usadas):
    while True:
        letra = input("Usa una letra:").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("¡PORFAVOR USA UNA LETRA DEL ABECEDARIO!")
        elif letra in letras_usadas:
            print(f"Ya usaste la letra '{letra}'. Intenta con otra.")
        else:
            return letra

def iniciar_ahorcado(*palabras, **configuración):
    print("=== JUEGO DEL AHORCADO ===")
    vidas = configuración.get("vidas", 6)
    pista = configuración.get("pista", "Categoría general")
    palabra_secreta = elegir_palabra(*palabras)
    letras_acertadas = []
    letras_incorrectas = []
    print(f"Pista de la partida: {pista}")
    print(f"Tienes {vidas} vidas disponibles. ¡Continuemos!\n")
    while vidas > 0:
        estado_actual = mostrar_tablero(palabra_secreta, letras_acertadas)
        print(f"Palabra: {estado_actual}")
        print(f"Fallos: {letras_incorrectas} | Vidas restantes: {vidas}")
        if "_" not in estado_actual:
            print(f"¡Felicidades! Adivinaste la palabra: '{palabra_secreta}'")
            return
        intento = pedir_letra(letras_acertadas + letras_incorrectas)
        if intento in palabra_secreta:
            letras_acertadas.append(intento)
            print(f"¡Bien hecho! La letra '{intento}' está en la palabra.\n")
        else:
            letras_incorrectas.append(intento)
            vidas -= 1
            print(f"Fallaste. La letra '{intento}' no está en la palabra. Te quedan {vidas} vidas.\n")
    print(f"¡AHORCADO! La palabra era: '{palabra_secreta}'. ¡Sigue intentando!")

iniciar_ahorcado("python","algorimo","variable","funcion","diccionario",
    vidas = 6,
    pista = "Conceptos fundamentales de programación"
)