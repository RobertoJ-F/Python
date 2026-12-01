print("===\n ANALIZADOR DE TEXTOS EN PYTHON \n====")
texto = input("Ingrese el texto o párrafo que deseas analizar: ")
texto_minusculas = texto.lower()

print ("\nAhora ingresa 3 letras individuales para buscarlas en tu texto: ")
letra_1 = input("Primera letra: ").lower()
letra_2 = input("Segunda letra: ").lower()
letra_3 = input("Tercera letra: ").lower()

cantidad_1 = texto_minusculas.count(letra_1)
cantidad_2 = texto_minusculas.count(letra_2)
cantidad_3 = texto_minusculas.count(letra_3)

lista_palabras = texto.split()
total_palabras = len(lista_palabras)

primera_letra = texto[0]
ultima_letra = texto[-1]

vista_previa = texto[0:15]

texto_invertido = texto[::-1]

contiene_python = "equipo" in texto_minusculas

print("\n=== RESULTADOS DEL ANÁLISIS ===")
print(f"\n1. CONTEO DE LETRAS: ")
print(f"  - La letra '{letra_1}' aparece {cantidad_1} veces.")
print(f"  - La letra '{letra_2}' aparece {cantidad_2} veces.")
print(f"  - La letra '{letra_3}' aparece {cantidad_3} veces.")


print(f"\n2. MÉTRICAS DE PALABRAS:")
print(f"   - Cantidad total de palabras: {total_palabras}")


print(f"\n3. INDEXACIÓN Y SUB-STRINGS:")
print(f"   - Letra inicial (índice 0): '{primera_letra}'")
print(f"   - Letra final (índice -1): '{ultima_letra}'")
print(f"   - Vista previa (primeros 15 caracteres): '{vista_previa}...'")
print(f"   - Texto invertido: '{texto_invertido}'")


print(f"\n4. BÚSQUEDA DE PALABRA CLAVE:")
print(f"   - ¿Aparece la palabra 'Python' en el texto?: {contiene_python}")