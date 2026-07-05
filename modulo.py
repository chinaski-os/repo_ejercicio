def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opcion: "))
            if 1 <= opcion <= 7:
                return opcion
            else:
                print("debe seleccionar una opcion valida.")
        except:
            print("debe seleccionar una opcion valida")


def stock_categoria(categoria,productos,inventario):
    total = 0

    for codigo in productos:
        if productos[codigo][1].lower() == categoria.lower():
            total += inventario[codigo[0]]
    
    print(f"stock total: {total}")

def buscar_precio(precio_min, precio_max, productos, inventario):

    lista = []

    for codigo in productos:

        precio = productos[codigo][2]
        stock = inventario[codigo][0]

    lista.sort()

    if len(lista) == 0:
        print("no hay productos en ese rango")
    else:
        for nombre, codigo in lista:
            print(f"{nombre} {codigo}")    

def buscar_codigo(codigo, productos):
    for cod in productos:
        if cod.lower() == codigo.lower():
            return True
    return False

def actualizar_precio(codigo,nuevo_precio,productos):

    for cod in productos:
        if cod.lower() == codigo.lower():
            productos[cod][2] = nuevo_precio
            return True
    return False
    
#validaciones
def validar_codigo(codigo,productos):

    if codigo.strip() == "":
        return False
    
    for cod in productos:
        if cod.lower() == codigo.lower():
            return False
    return True
    

def validar_nombre(nombre):
    
    if nombre.strip() == "":
        return False
    
    return True

def validar_categoria(categoria):
    if categoria.strip() == "":
        return False
    return True

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_disponibilidad(disponible):
    disponible = disponible.lower()

    if disponible == "s":
        return True
    if disponible == "n":
        return True
    return False

def validar_stock(stock):
    if stock >= 0:
        return True
    return False

def validar_vendidos(vendidos):
    if vendidos >= 0:
        return True
    return False
#opcion 4
def agregar_producto(
        codigo,nombre,categoria,precio,disponibilidad,
        stock,vendidos,productos,inventario
        ):
    
    if buscar_codigo(codigo, productos):
        return False
    
    if disponibilidad.lower() == "s":
        disponible = True
    else:
        disponible = False
    
    productos[codigo] = [
        nombre,
        categoria,
        precio,
        disponible
    ]

    inventario[codigo] = [
        stock,
        vendidos
    ]
    
    return True

    

def eliminar_producto(codigo,productos,inventario):

    for cod in productos:

        if cod.lower() == codigo.lower():

            del productos[cod]
            del inventario[cod]
    
            return True
    return False

def mostrar_productos(productos, inventario):
    for codigo in productos:

        print(f"CODIGO: {codigo}")
        print("--------------------------")
        print(f"Nombre: {productos[codigo][0]}")
        print(f"Categoría: {productos[codigo][1]}")
        print(f"Precio: ${productos[codigo][2]}")
        print(f"Disponible: {productos[codigo][3]}")
        print(f"Stock: {inventario[codigo][0]}")
        print(f"Vendidos: {inventario[codigo][1]}")
        print("--------------------------")


    