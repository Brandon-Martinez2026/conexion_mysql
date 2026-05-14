# Importa la librería que permite conectar Python con MySQL
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost", user="root", password="123456789", database="ferreteria_db"
)
# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
cursor = conexion.cursor()
# catalogo = [] Esta lista la eliminar
# Muestra un mensaje de bienvenida
print(" Bienvenido al Sistema de Gestión de ferreteria\n")

# Bucle principal del sistema
while True:
    print("Seleccione una opción:")
    print("1. Agregar un producto")
    print("2. Eliminar un producto")
    print("3. Mostrar inventario de productos")
    print("4. Salir")

    # Solicita la opción del usuario
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opcion 1: Agregar Producto        
    if opcion == "1":
        producto = input("Ingrese el nombre del producto a agregar: ").strip()
        # catalogo.append(producto) Se elimina esta funcion de append
        # Prepara una instrucción SQL para insertar un producto en la tabla productos.
        if producto:
            sql = "INSERT INTO productos (nombre) VALUES (%s)"
            valores = (producto,)
            # Ejecuta la instrucción SQL usando el valor ingresado por el usuario.
            cursor.execute(sql, valores)
            # Guarda definitivamente el cambio en la base de datos.
            conexion.commit()

            print(f"✅ Producto '{producto}' agregado al inventario.\n")
        else:
            print("⚠ No puede agregar un producto vacío.\n")
    # Opcion 2: Eliminar Producto
    elif opcion == "2":
        producto = input("Ingrese el nombre del producto a eliminar: ").strip()
        # if producto in catalogo:
        # Prepara la instrucción SQL para eliminar el producto que coincida con el nombre.
        sql = "DELETE FROM productos WHERE nombre = %s"
        valores = (producto,)
        # Ejecuta la instrucción para eliminar el producto.
        cursor.execute(sql, valores)
        # Guarda el cambio en la base de datos.
        conexion.commit()
        # Verifica si se eliminó al menos un registro.
        if cursor.rowcount > 0:
            print(f"🗑 Producto '{producto}' eliminado del inventario.\n")
        else:
            print(f"⚠ El producto '{producto}' no se encuentra en el inventario.\n")

    elif opcion == "3":
        # Ejecuta una consulta para obtener todos los productos registrados.
        cursor.execute("SELECT id, nombre FROM productos")
        # Guarda todos los resultados obtenidos en la variable productos.
        productos = cursor.fetchall()
        # Verifica si no hay productos registrados.
        if len(productos) == 0:
            print(" El inventario está vacío. No hay productos registrados.\n")
        else:
            print("\n Inventario de Productos:")
            # Recorre uno por uno los productos obtenidos de MySQL.
            for producto in productos:
                # Muestra el id y el nombre del producto.
                # producto[0] representa el ID.
                # producto[1] representa el nombre.
                print(f"{producto[0]}. {producto[1]}")
            print()

    elif opcion == "4":
        print("👋 Gracias por usar el sistema de ferreteria. ¡Hasta pronto!")
        # Rompe el ciclo while y finaliza el menú.
        break

    else:
        print("❌ Opción inválida. Ingrese un número del 1 al 4.\n")
# Cierra el cursor.
cursor.close()
# Cierra la conexión con MySQL.
conexion.close()
