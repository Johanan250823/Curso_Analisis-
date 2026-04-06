# ================================
# GESTOR DE INVENTARIO LIBRERÍA
# ================================

inventario = []

# Tupla de categorías válidas
CATEGORIAS = ("utiles", "libros", "tecnologia", "oficina")

# ================================
# FUNCIONES AUXILIARES
# ================================

def limpiar_texto(texto):
    return texto.strip().lower()

def codigo_existe(codigo):
    for p in inventario:
        if p["codigo"] == codigo:
            return True
    return False

def buscar_por_codigo(codigo):
    for p in inventario:
        if p["codigo"] == codigo:
            return p
    return None

# ================================
# FUNCIONES PRINCIPALES
# ================================

def registrar_producto():
    print("\n--- REGISTRAR PRODUCTO ---")
    
    codigo = input("Código: ").strip()
    if codigo_existe(codigo):
        print("❌ El código ya existe")
        return

    nombre = limpiar_texto(input("Nombre: "))
    if nombre == "":
        print("❌ Nombre vacío")
        return

    categoria = limpiar_texto(input(f"Categoría {CATEGORIAS}: "))
    if categoria not in CATEGORIAS:
        print("❌ Categoría no válida")
        return

    try:
        precio = float(input("Precio: "))
        if precio <= 0:
            print("❌ Precio inválido")
            return
    except:
        print("❌ Precio incorrecto")
        return

    try:
        stock = int(input("Stock: "))
        if stock < 0:
            print("❌ Stock inválido")
            return
    except:
        print("❌ Stock incorrecto")
        return

    proveedor = limpiar_texto(input("Proveedor: "))
    descripcion = limpiar_texto(input("Descripción: "))
    estado = "disponible" if stock > 0 else "agotado"

    producto = {
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "stock": stock,
        "proveedor": proveedor,
        "descripcion": descripcion,
        "estado": estado
    }

    inventario.append(producto)
    print("✅ Producto registrado")

# ================================

def mostrar_inventario():
    print("\n--- INVENTARIO ---")
    for p in inventario:
        print(p)

# ================================

def buscar_codigo():
    codigo = input("Ingrese código: ")
    producto = buscar_por_codigo(codigo)
    if producto:
        print(producto)
    else:
        print("❌ No encontrado")

# ================================

def buscar_nombre_categoria():
    texto = limpiar_texto(input("Buscar: "))
    encontrados = []

    for p in inventario:
        if texto in p["nombre"] or texto in p["categoria"]:
            encontrados.append(p)

    if encontrados:
        for p in encontrados:
            print(p)
    else:
        print("❌ No hay coincidencias")

# ================================

def actualizar_producto():
    codigo = input("Código: ")
    producto = buscar_por_codigo(codigo)

    if not producto:
        print("❌ No existe")
        return

    try:
        nuevo_precio = float(input("Nuevo precio: "))
        nuevo_stock = int(input("Nuevo stock: "))

        if nuevo_precio <= 0 or nuevo_stock < 0:
            print("❌ Datos inválidos")
            return

        producto["precio"] = nuevo_precio
        producto["stock"] = nuevo_stock
        producto["estado"] = "disponible" if nuevo_stock > 0 else "agotado"

        print("✅ Actualizado")

    except:
        print("❌ Error en datos")

# ================================

def eliminar_producto():
    codigo = input("Código: ")
    producto = buscar_por_codigo(codigo)

    if producto:
        inventario.remove(producto)
        print("✅ Eliminado")
    else:
        print("❌ No existe")

# ================================

def productos_criticos():
    print("\n--- STOCK CRÍTICO ---")
    for p in inventario:
        if p["stock"] == 0:
            print("AGOTADO:", p)
        elif p["stock"] < 5:
            print("CRÍTICO:", p)

# ================================

def estadisticas():
    if not inventario:
        print("❌ Inventario vacío")
        return

    mas_caro = max(inventario, key=lambda x: x["precio"])
    mas_barato = min(inventario, key=lambda x: x["precio"])

    total = sum(p["precio"] * p["stock"] for p in inventario)

    print("\n--- ESTADÍSTICAS ---")
    print("Más caro:", mas_caro)
    print("Más barato:", mas_barato)
    print("Valor total:", total)

    # Por categoría
    conteo_cat = {}
    for p in inventario:
        cat = p["categoria"]
        conteo_cat[cat] = conteo_cat.get(cat, 0) + 1

    print("\nProductos por categoría:")
    for k, v in conteo_cat.items():
        print(k, ":", v)

    # Por proveedor
    conteo_prov = {}
    for p in inventario:
        prov = p["proveedor"]
        conteo_prov[prov] = conteo_prov.get(prov, 0) + 1

    print("\nProductos por proveedor:")
    for k, v in conteo_prov.items():
        print(k, ":", v)

# ================================
# MENÚ
# ================================

def menu():
    while True:
        print("\n===== MENÚ =====")
        print("1. Registrar producto")
        print("2. Mostrar inventario")
        print("3. Buscar por código")
        print("4. Buscar por nombre/categoría")
        print("5. Actualizar producto")
        print("6. Eliminar producto")
        print("7. Ver productos críticos")
        print("8. Estadísticas")
        print("9. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            buscar_codigo()
        elif opcion == "4":
            buscar_nombre_categoria()
        elif opcion == "5":
            actualizar_producto()
        elif opcion == "6":
            eliminar_producto()
        elif opcion == "7":
            productos_criticos()
        elif opcion == "8":
            estadisticas()
        elif opcion == "9":
            print("👋 Saliendo...")
            break
        else:
            print("❌ Opción inválida")

# ================================
# EJECUCIÓN
# ================================

menu()