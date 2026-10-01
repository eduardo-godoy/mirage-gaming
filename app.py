productos = []

while True:
    print("=" * 40)
    print("Sistema de gestion de productos - Mirage Gaming")
    print("=" * 40)
    print("1. Agregar Productos")
    print("2. Mostrar Productos")
    print("3. Buscar Productos")
    print("4. Eliminar Productos")
    print("5. Salir")

    option = input("Elegí una opción (del 1 al 5): ").strip()

    # ==========================================
    # AGREGAR PRODUCTO
    # ==========================================
    if option == "1":

        while True:
            print("\n--- Agregar Producto ---")

            nombre = input("Nombre del producto: ").strip()
            while nombre == "":
                print("Por favor completar el campo Nombre")
                nombre = input("Nombre del producto: ").strip()

            categoria = input("Categoria del producto: ").strip()
            while categoria == "":
                print("Por favor completar el campo Categoria")
                categoria = input("Categoria del producto: ").strip()

            precio_str = input("Precio (sin centavos): ").strip()

            while not precio_str.isdigit() or int(precio_str) <= 0:
                print("Error, el precio tiene que ser un número entero mayor a 0")
                precio_str = input("Precio (sin centavos): ").strip()

            precio = int(precio_str)

            datos = [nombre, categoria, precio]
            productos.append(datos)

            print("\n¡Producto agregado exitosamente!")

            # Submenú después de agregar
            print("\n¿Qué querés hacer ahora?")
            print("1. Volver al menú principal")
            print("2. Agregar otro producto")

            opcion_agregar = input("Elegí una opción (1 o 2): ").strip()

            while opcion_agregar not in ["1", "2"]:
                print("Opción inválida. Elegí 1 o 2.")
                opcion_agregar = input("Elegí una opción (1 o 2): ").strip()

            if opcion_agregar == "1":
                break

    # ==========================================
    # MOSTRAR PRODUCTOS
    # ==========================================
    elif option == "2":
        print("\n--- Lista de Productos ---")

        if len(productos) == 0:
            print("No hay productos cargados.")
        else:
            for i in range(len(productos)):
                print(
                    f"ID: {i+1} - Nombre: {productos[i][0]} - "
                    f"Categoria: {productos[i][1]} - Precio: ${productos[i][2]}"
                )

    # ==========================================
    # BUSCAR PRODUCTO
    # ==========================================
    elif option == "3":

        while True:
            print("\n--- Buscar Producto ---")

            if len(productos) == 0:
                print("No hay productos cargados.")
                break

            busqueda = input(
                "Nombre del producto a buscar: "
            ).strip().lower()

            while busqueda == "":
                print("Por favor ingrese un término de búsqueda.")
                busqueda = input(
                    "Nombre del producto a buscar: "
                ).strip().lower()

            encontrado = 0

            for i in range(len(productos)):
                if busqueda in productos[i][0].lower():
                    print(
                        f"ID: {i+1} - Nombre: {productos[i][0]} - "
                        f"Categoría: {productos[i][1]} - "
                        f"Precio: ${productos[i][2]}"
                    )
                    encontrado += 1

            if encontrado == 0:
                print("No se encontró ningún resultado.")

            # Submenú después de buscar
            print("\n¿Qué querés hacer ahora?")
            print("1. Volver al menú principal")
            print("2. Buscar otro producto")

            opcion_buscar = input("Elegí una opción (1 o 2): ").strip()

            while opcion_buscar not in ["1", "2"]:
                print("Opción inválida. Elegí 1 o 2.")
                opcion_buscar = input("Elegí una opción (1 o 2): ").strip()

            if opcion_buscar == "1":
                break

    # ==========================================
    # ELIMINAR PRODUCTO
    # ==========================================
    elif option == "4":

        while True:
            print("\n--- Eliminar Producto ---")

            if len(productos) == 0:
                print("No hay productos cargados.")
                break

            for i in range(len(productos)):
                print(
                    f"ID: {i+1} - Nombre: {productos[i][0]} - "
                    f"Categoria: {productos[i][1]} - "
                    f"Precio: ${productos[i][2]}"
                )

            id_eliminar = input(
                "\nNúmero de ID del producto a eliminar: "
            ).strip()

            while (
                not id_eliminar.isdigit()
                or int(id_eliminar) < 1
                or int(id_eliminar) > len(productos)
            ):
                print(
                    f"Por favor ingrese un ID válido entre 1 y {len(productos)}"
                )
                id_eliminar = input(
                    "Número de ID del producto a eliminar: "
                ).strip()

            posicion = int(id_eliminar) - 1
            eliminado = productos.pop(posicion)

            print(f"\nProducto eliminado: {eliminado[0]}")

            # Submenú después de eliminar
            print("\n¿Qué querés hacer ahora?")
            print("1. Volver al menú principal")
            print("2. Eliminar otro producto")

            opcion_eliminar = input("Elegí una opción (1 o 2): ").strip()

            while opcion_eliminar not in ["1", "2"]:
                print("Opción inválida. Elegí 1 o 2.")
                opcion_eliminar = input(
                    "Elegí una opción (1 o 2): "
                ).strip()

            if opcion_eliminar == "1":
                break

    # ==========================================
    # SALIR
    # ==========================================
    elif option == "5":
        print("\nPrograma finalizado. ¡Hasta luego!")
        break

    # ==========================================
    # OPCIÓN INVÁLIDA
    # ==========================================
    else:
        print("\nOpción inválida. Seleccione una opción del 1 al 5.")