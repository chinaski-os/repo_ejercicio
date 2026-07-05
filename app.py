import modulo

productos = {
    "P101" : ["Cuaderno", "Papeleria", 2490, True],
    "P102" : ["Lapiz", "Papeleria", 590, True],
    "P103" : ["Botella", "Accesprops", 24990, False],
    "P104" : ["Mochila", "Accesorios", 6990, False]
}

inventario = {
    "P101":[30,15],
    "P102":[120,50],
    "P103":[0,10],
    "P104":[8,25]
}

while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por categoría")
    print("2. Buscar productos por rango de precio")
    print("3. Actualizar precio")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Mostrar productos")
    print("7. Salir")
    print("====================================")

    opcion = modulo.leer_opcion()

    match opcion:

        # ============================
        # OPCIÓN 1
        # ============================
        case 1:

            categoria = input("Ingrese la categoría: ")
            modulo.stock_categoria(categoria, productos, inventario)

        # ============================
        # OPCIÓN 2
        # ============================
        case 2:

            while True:
                try:
                    precio_min = int(input("Ingrese precio mínimo: "))
                    break
                except ValueError:
                    print("Debe ingresar un número entero.")

            while True:
                try:
                    precio_max = int(input("Ingrese precio máximo: "))
                    break
                except ValueError:
                    print("Debe ingresar un número entero.")

            modulo.buscar_precio(precio_min, precio_max, productos, inventario)

        # ============================
        # OPCIÓN 3
        # ============================
        case 3:

            while True:

                codigo = input("Ingrese código: ")

                if modulo.buscar_codigo(codigo, productos):

                    while True:

                        try:

                            nuevo_precio = int(input("Nuevo precio: "))

                            if modulo.validar_precio(nuevo_precio):
                                break
                            else:
                                print("Precio inválido.")

                        except ValueError:
                            print("Debe ingresar un número.")

                    modulo.actualizar_precio(codigo, nuevo_precio, productos)

                    print("Precio actualizado correctamente.")

                else:

                    print("Código inexistente.")

                continuar = input("¿Desea actualizar otro producto? (s/n): ").lower()

                if continuar != "s":
                    break

        # ============================
        # OPCIÓN 4
        # ============================
        case 4:

            while True:

                codigo = input("Código: ")

                if modulo.validar_codigo(codigo, productos):
                    break

                print("Código inválido.")

            while True:

                nombre = input("Nombre: ")

                if modulo.validar_nombre(nombre):
                    break

                print("Nombre inválido.")

            while True:

                categoria = input("Categoría: ")

                if modulo.validar_categoria(categoria):
                    break

                print("Categoría inválida.")

            while True:

                try:

                    precio = int(input("Precio: "))

                    if modulo.validar_precio(precio):
                        break

                    print("Precio inválido.")

                except ValueError:

                    print("Debe ingresar un número entero.")

            while True:

                disponible = input("Disponible (s/n): ")

                if modulo.validar_disponibilidad(disponible):
                    break

                print("Debe ingresar s o n.")

            while True:

                try:

                    stock = int(input("Stock: "))

                    if modulo.validar_stock(stock):
                        break

                    print("Stock inválido.")

                except ValueError:

                    print("Debe ingresar un número entero.")

            while True:

                try:

                    vendidos = int(input("Vendidos: "))

                    if modulo.validar_vendidos(vendidos):
                        break

                    print("Cantidad inválida.")

                except ValueError:

                    print("Debe ingresar un número entero.")

            if modulo.agregar_producto(
                codigo,
                nombre,
                categoria,
                precio,
                disponible,
                stock,
                vendidos,
                productos,
                inventario
            ):

                print("Producto agregado correctamente.")

            else:

                print("No fue posible agregar el producto.")

        # ============================
        # OPCIÓN 5
        # ============================
        case 5:

            codigo = input("Ingrese código del producto: ")

            if modulo.eliminar_producto(codigo, productos, inventario):
                print("Producto eliminado correctamente.")
            else:
                print("Código inexistente.")

        # ============================
        # OPCIÓN 6
        # ============================
        case 6:

            modulo.mostrar_productos(productos, inventario)

        # ============================
        # OPCIÓN 7
        # ============================
        case 7:

            print("Gracias por utilizar el sistema.")
            break