print("=======\n CALCULADORA DE COMISIONES (13%) \n=======")
nombre_del_vendedor = input("Porfavor, ingresa tu nombre: ")
ventas_de_texto = input("Ingresa el total de tus ventas de este mes (en $): ")
numero_de_ventas = float(ventas_de_texto)
porcentaje_comision = 13
comision_exacta = (numero_de_ventas * porcentaje_comision) / 100
comision_final = round(comision_exacta, 2)
print(f"\nHola {nombre_del_vendedor}, tus comisiones exactas de este mes son de: ${comision_final}" )