from pathlib import Path

RUTA_BASE = Path.cwd() / "Recetas"

def inicializar_recetario():
    categorias_iniciales = ["Carnes", "Ensaladas", "Postres"]
    for categoria in categorias_iniciales:
        (RUTA_BASE / categoria).mkdir(parents=True, exist_ok=True)
    receta_ejemplo = RUTA_BASE / "Postres" / "Brownie.txt"
    if not receta_ejemplo.exists():
        receta_ejemplo.write_text(
            "Ingredientes: Chocolate amargo, mantequilla, huevos, azúcar, y harina.\n"
            "Preparación: Fundir el chocolate, mezclar todo y hornear 25 minutos a 180°C",
            encoding="utf-8"
        )

def contar_recetas_totales():
    return len(list(RUTA_BASE.rglob("*.txt")))

def elegir_categoria():
    categorias = [carpeta for carpeta in RUTA_BASE.iterdir() if carpeta.is_dir()]
    if not categorias:
        print("No hay categorías aún")
        return None
    print("\nCategorías disponibles: ")
    for indice, carpeta in enumerate(categorias, start=1):
        print(f" [{indice}]{carpeta.name}")
    opcion = int(input("Selecciona el número de la categoría: ")) - 1
    if 0 <= opcion < len(categorias):
        return categorias[opcion]
    print("Opción inválida")
    return None

def elegir_receta(ruta_categoria):
    recetas = list(ruta_categoria.glob("*.txt"))
    if not recetas:
        print(f"Esta categoría aún no tiene recetas guardadas.")
    return None

    print(f"\nRecetas en '{ruta_categoria.name}':")
    for indice, archivo in enumerate(recetas, start=1):
        print(f"  [{indice}] {archivo.stem}")
    opcion = int(input("Selecciona el número de la receta: ")) - 1
    if 0 <= opcion < len(recetas):
        return recetas[opcion]
    print("Opción de receta inválida.")
    return None

def leer_receta():
    categoria = elegir_categoria()
    if categoria:
        receta = elegir_receta(categoria)
        if receta:
            print(f"\n--- 📖 {receta.stem.upper()} ---")
            contenido = receta.read_text(encoding="utf-8")
            print(contenido)
            print("-" * 35)

def crear_receta():
    categoria = elegir_categoria()
    if categoria:
        nombre = input("Escribe el nombre de la nueva receta: ").strip().replace(" ", "_")
        contenido = input("Escribe los ingredientes y preparación:\n> ")
        nueva_ruta = categoria / f"{nombre}.txt"
        nueva_ruta.write_text(contenido, encoding="utf-8")
        print(f"Receta '{nombre}' guardada exitosamente en '{categoria.name}'.")

def actualizar_receta():
    categoria = elegir_categoria()
    if categoria:
        receta = elegir_receta(categoria)
        if receta:
            nota_extra = input("Escribe la nota o paso adicional que deseas agregar:\n> ")
            with open(receta, mode="a", encoding="utf-8") as archivo:
                archivo.write(f"\n[Nota agregada]: {nota_extra}")
            print(f"La receta '{receta.stem}' ha sido actualizada.")

def eliminar_receta():
    categoria = elegir_categoria()
    if categoria:
        receta = elegir_receta(categoria)
        if receta:
            receta.unlink()
            print(f"La receta '{receta.stem}' ha sido eliminada.")

def crear_categoria():
    nombre_cat = input("Nombre de la nueva categoría: ").strip().replace(" ", "_")
    nueva_carpeta = RUTA_BASE / nombre_cat
    nueva_carpeta.mkdir(exist_ok=True)
    print(f"📁 Categoría '{nombre_cat}' lista para usar.")

def ejecutar_menu():
    inicializar_recetario()
    while True:
        print("\n=================================================")
        print("RECETARIO DIGITAL PYTHON (CRUD)")
        print("=================================================")
        print(f"Ubicación: {RUTA_BASE}")
        print(f"📊 Total de recetas almacenadas: {contar_recetas_totales()}\n")
        print("[1] Leer una receta")
        print("[2] Crear nueva receta")
        print("[3] Actualizar receta existente (añadir nota)")
        print("[4] Eliminar una receta")
        print("[5] Crear nueva categoría")
        print("[6] Salir del programa")
        eleccion = input("\nElige una opción (1-6): ").strip()
        match eleccion:
            case "1":
                leer_receta()
            case "2":
                crear_receta()
            case "3":
                actualizar_receta()
            case "4":
                eliminar_receta()
            case "5":
                crear_categoria()
            case "6":
                print("👋 ¡Hasta luego! Tus recetas quedaron guardadas en el disco.")
                break
            case _:
                print("⚠️ Opción no válida. Ingresa un número del 1 al 6.")

if __name__ == "__main__":
    ejecutar_menu()