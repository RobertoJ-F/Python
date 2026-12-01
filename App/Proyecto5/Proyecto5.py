print(f"===\n SISTEMA DE EVALUACIÓN CREDITICIA EN PYTHON\n===")
nombre = input("Nombre completo del solicitante: ")
edad = int(input("Edad (en años): "))
ingresos = float(input("Ingresos mensuales netos (en $): "))
puntuaje = int(input("Puntuaje de crédito (0-1000): "))
mora_respuesta = input("¿Tienes deudas en mora actualmente? (si/no): ").strip().lower()
tiene_mora = (mora_respuesta == "si")

print("\n Analizando perfil de riesgo... \n")
print("=== \n DICTAMEN DE SOLICITUD\n===")
if edad < 18 or tiene_mora:
    print(f"Estado: RECHAZADO")
    print(f"Solicitante: {nombre}")
    if edad < 18:
        print("Motivo: Debe ser mayor de 18 años para solicitar productos financieros.")      
    if tiene_mora:
        print("Motivo: Presenta reportes de mora activos en el sistema")
elif ingresos >= 2500 and puntuaje >= 750 and not tiene_mora:
    cupo_aprovado = ingresos * 4
    print(f"Estado: APROBADO DIRECTO")
    print(f"Solicitante: {nombre}")
    print(f"Cupo máximo autorizado: ${cupo_aprovado:.2f}")
    print("Beneficio: Tasa preferancial sin necesidad de codeudor.")
elif ingresos >= 1500 and puntuaje >= 600:
    cupo_condicionado = ingresos * 2
    print(f"Estado: APROBADO CON CONDICIONES")
    print(f"Solicitante: {nombre}")
    print(f"Cupo pre-aprovado: ${cupo_condicionado:.2f}")
    print("Requisito: Debe presentar un codeudor con ingresos demostrables")
else:
    print(f"Estado: RECHAZADO POR PERFIL FINANCIERO")
    print(f"Solicitante: {nombre}")
    print("Motivo: Los ingresos mensuales o el puntuaje crediticio no alcanzan el mínimo requerido.")