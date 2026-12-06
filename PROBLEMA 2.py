#NOMBRE DEL ESTUDIANTE: Angi Xiomara Talero Alarcón
#GRUPO:453
#PROBLEMA 1
#CODIGO FUENTE: autoría propia

# ==================================================
# SISTEMA DE PROMOCIONES DE UN RESTAURANTE
# FASE 5 - FUNDAMENTOS DE PROGRAMACION
# PROBLEMA 2
# ==================================================

# CONFIGURACION DE PROMOCIONES

DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 20000

CATEGORIAS = [
    "Platos fuertes",
    "Bebidas",
    "Postres",
    "Saludables"
]

# MATRIZ INICIAL DE PRODUCTOS

productos = [
    ["Hamburguesa", "Platos fuertes", 25000],
    ["Pizza", "Platos fuertes", 32000],
    ["Ensalada", "Saludables", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Carne asada", "Platos fuertes", 35000],
    ["Helado", "Postres", 12000]
]


# FUNCION PARA FORMATEAR PRECIOS

def formato_dinero(valor):
    return "$" + format(int(valor), ",").replace(",", ".")


# FUNCION PARA CALCULAR EL PRECIO FINAL

def calcular_precio(precio_base, categoria):

    if categoria.lower() == CATEGORIA_OBJETIVO.lower() and precio_base > UMBRAL:

        valor_descuento = precio_base * DESCUENTO
        precio_final = precio_base - valor_descuento

    else:
        valor_descuento = 0
        precio_final = precio_base

    return valor_descuento, precio_final


# FUNCION PARA MOSTRAR UN PRODUCTO

def mostrar_producto(producto):

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    descuento, precio_final = calcular_precio(
        precio_base, categoria
    )

    print("\n------------------------------------------")
    print("PRODUCTO:", nombre)
    print("CATEGORIA:", categoria)
    print("PRECIO BASE:", formato_dinero(precio_base))
    print("DESCUENTO:", formato_dinero(descuento))
    print("PRECIO FINAL:", formato_dinero(precio_final))

    if descuento > 0:
        print("ESTADO: PROMOCION APLICADA")
    else:
        print("ESTADO: SIN PROMOCION")

    print("------------------------------------------")


# FUNCION PARA MOSTRAR TODO EL MENU

def mostrar_menu():

    print("\n")
    print("==========================================")
    print("       RESTAURANTE - MENU PRINCIPAL")
    print("==========================================")
    print("1. Ver todos los productos")
    print("2. Registrar un producto nuevo")
    print("3. Calcular promocion de un producto")
    print("4. Buscar producto")
    print("5. Resumen de promociones")
    print("6. Salir")
    print("==========================================")


# FUNCION PARA REGISTRAR PRODUCTOS

def registrar_producto():

    print("\n--- REGISTRAR NUEVO PRODUCTO ---")

    nombre = input("Nombre del producto: ").strip()

    if nombre == "":
        print("El nombre no puede estar vacio.")
        return

    print("\nCategorias disponibles:")

    for i in range(len(CATEGORIAS)):
        print(i + 1, ".", CATEGORIAS[i])

    try:
        opcion_categoria = int(input("Seleccione una categoria: "))

        if opcion_categoria < 1 or opcion_categoria > len(CATEGORIAS):
            print("Categoria no valida.")
            return

        categoria = CATEGORIAS[opcion_categoria - 1]

        precio = float(input("Ingrese el precio base: "))

        if precio <= 0:
            print("El precio debe ser mayor que cero.")
            return

        nuevo_producto = [nombre, categoria, precio]

        productos.append(nuevo_producto)

        print("\nPRODUCTO REGISTRADO CORRECTAMENTE")
        mostrar_producto(nuevo_producto)

    except ValueError:
        print("Error: Ingrese un numero valido.")


# FUNCION PARA BUSCAR PRODUCTOS

def buscar_producto():

    nombre_buscar = input(
        "\nIngrese el nombre del producto: "
    ).strip()

    encontrado = False

    for producto in productos:

        if producto[0].lower() == nombre_buscar.lower():

            mostrar_producto(producto)
            encontrado = True
            break

    if encontrado == False:
        print("\nEl producto no se encuentra registrado.")


# FUNCION PARA CALCULAR UNA PROMOCION

def calcular_promocion():

    nombre_buscar = input(
        "\nIngrese el nombre del producto: "
    ).strip()

    encontrado = False

    for producto in productos:

        if producto[0].lower() == nombre_buscar.lower():

            mostrar_producto(producto)
            encontrado = True
            break

    if encontrado == False:
        print("\nNo se encontro el producto.")


# FUNCION PARA MOSTRAR EL RESUMEN

def resumen_promociones():

    cantidad_promociones = 0
    ahorro_total = 0

    for producto in productos:

        descuento, precio_final = calcular_precio(
            producto[2], producto[1]
        )

        if descuento > 0:
            cantidad_promociones += 1
            ahorro_total += descuento

    print("\n==========================================")
    print("       RESUMEN DE PROMOCIONES")
    print("==========================================")
    print("Total de productos:", len(productos))
    print("Productos con descuento:", cantidad_promociones)
    print("Productos sin descuento:", len(productos) - cantidad_promociones)
    print("Ahorro total posible:", formato_dinero(ahorro_total))
    print("Porcentaje de descuento: 15%")
    print("Categoria objetivo:", CATEGORIA_OBJETIVO)
    print("Precio minimo establecido:", formato_dinero(UMBRAL))
    print("==========================================")


# PROGRAMA PRINCIPAL

while True:

    mostrar_menu()

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":

        print("\n--- MENU COMPLETO DEL RESTAURANTE ---")

        for producto in productos:
            mostrar_producto(producto)

    elif opcion == "2":

        registrar_producto()

    elif opcion == "3":

        calcular_promocion()

    elif opcion == "4":

        buscar_producto()

    elif opcion == "5":

        resumen_promociones()

    elif opcion == "6":

        print("\nGracias por utilizar nuestro sistema.")
        print("FIN DEL PROGRAMA")
        break

    else:

        print("\nOpcion incorrecta. Intente nuevamente.")
