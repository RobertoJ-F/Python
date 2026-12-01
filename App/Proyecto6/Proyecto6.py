import random

print("===\n ADIVINA EL NÚMERO SECRETO (0 - 100) \n===")
nombre_del_jugador = input("Ingresa tu nombre de jugador: ")

numero_secreto = random.randint(0, 100)

intentos_maximos = 8

intentos_realizados = 0

adivinado = False

historial_intentos = []

print(f"Hola {nombre_del_jugador}! He pensando en un número entre 0 y 100.")

print(f"Tienes exactamente {intentos_maximos} intentos para descubrirlo. ¡Suerte!.\n")

while intentos_realizados < intentos_maximos and not adivinado:
    intentos_restantes = intentos_maximos - intentos_realizados
    print(f"--- Turno {intentos_realizados + 1} de {intentos_maximos}(Te quedan {intentos_restantes})---")
    estimacion = int(input("Ingresa tu número: "))
    match estimacion:
        case _ if estimacion < 0 or estimacion > 100:
            print("⚠️ Número fuera de rango. Debe estar entre 0 y 100. Este turno no se descontará.\n")
            continue
            
        # Segunda opción: si el número escrito es exactamente igual al número secreto
        case _ if estimacion == numero_secreto:
            # Suma 1 al contador de intentos usados
            intentos_realizados += 1
            # Anota este número ganador en la libreta del historial
            historial_intentos.append(estimacion)
            # Enciende el interruptor de victoria (Verdadero) para que el juego se detenga
            adivinado = True
            # Felicita al jugador escribiendo su nombre en mayúsculas y le dice en cuántos turnos ganó
            print(f"\n🎉 ¡INCREÍBLE, {nombre_jugador.upper()}! Adivinaste el número {numero_secreto} en {intentos_realizados} intentos.")
            
        # Tercera opción: si el número escrito es más pequeño que el número secreto
        case _ if estimacion < numero_secreto:
            # Suma 1 al contador de intentos usados
            intentos_realizados += 1
            # Anota este número en la libreta del historial
            historial_intentos.append(estimacion)
            # Le da una pista diciéndole que busque un número más grande
            print("📈 Incorrecto. El número secreto es MAYOR.\n")
            
        # Cuarta opción: si no pasó nada de lo anterior (significa que el número es más grande que el secreto)
        case _:
            # Suma 1 al contador de intentos usados
            intentos_realizados += 1
            # Anota este número en la libreta del historial
            historial_intentos.append(estimacion)
            # Le da una pista diciéndole que busque un número más pequeño
            print("📉 Incorrecto. El número secreto es MENOR.\n")


# Cuando el juego termina, revisa si el interruptor de victoria sigue apagado (es decir, si perdió)
if not adivinado:
    # Muestra un mensaje avisando que se le acabaron las oportunidades
    print(f"\n💀 ¡GAME OVER! Se agotaron tus {intentos_maximos} intentos.")
    # Le revela cuál era el número secreto que nunca encontró
    print(f"El número secreto era: {numero_secreto}")
