# Importa la librería que permite conectar Python con MySQL
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost", user="root", password="123456789", database="restaurante_db"
)
# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
cursor = conexion.cursor()
# catalogo = [] Esta lista la eliminar
# Muestra un mensaje de bienvenida
print("🍽 Bienvenido al Sistema de Gestión de Restaurante\n")

# Bucle principal del sistema
while True:
    print("Seleccione una opción:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar menu de platos")
    print("4. Salir")

    # Solicita la opción del usuario
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opcion 1: Agregar Plato
    if opcion == "1":
        plato = input("Ingrese el nombre del plato a agregar: ").strip()
        # catalogo.append(plato) Se elimina esta funcion de append
        # Prepara una instrucción SQL para insertar un plato en la tabla platos.
        if plato:
            sql = "INSERT INTO platos (nombre) VALUES (%s)"
            valores = (plato,)
            # Ejecuta la instrucción SQL usando el valor ingresado por el usuario.
            cursor.execute(sql, valores)
            # Guarda definitivamente el cambio en la base de datos.
            conexion.commit()

            print(f"✅ Plato '{plato}' agregado al menú.\n")
        else:
            print("⚠ No puede agregar un plato vacío.\n")
    # Opcion 2: Eliminar Plato
    elif opcion == "2":
        plato = input("Ingrese el nombre del plato a eliminar: ").strip()
        # if plato in catalogo:
        # Prepara la instrucción SQL para eliminar el plato que coincida con el nombre.
        sql = "DELETE FROM platos WHERE nombre = %s"
        valores = (plato,)
        # Ejecuta la instrucción para eliminar el plato.
        cursor.execute(sql, valores)
        # Guarda el cambio en la base de datos.
        conexion.commit()
        # Verifica si se eliminó al menos un registro.
        if cursor.rowcount > 0:
            print(f"🗑 Plato '{plato}' eliminado del menú.\n")
        else:
            print(f"⚠ El plato '{plato}' no se encuentra en el menú.\n")

    elif opcion == "3":
        # Ejecuta una consulta para obtener todos los platos registrados.
        cursor.execute("SELECT id, nombre FROM platos")
        # Guarda todos los resultados obtenidos en la variable platos.
        platos = cursor.fetchall()
        # Verifica si no hay platos registrados.
        if len(platos) == 0:
            print("📖 El menú está vacío. No hay platos registrados.\n")
        else:
            print("\n🍽 Menú de Platos:")
            # Recorre uno por uno los platos obtenidos de MySQL.
            for plato in platos:
                # Muestra el id y el nombre del plato.
                # plato[0] representa el ID.
                # plato[1] representa el nombre.
                print(f"{plato[0]}. {plato[1]}")
            print()

    elif opcion == "4":
        print("👋 Gracias por usar el sistema de restaurante. ¡Hasta pronto!")
        # Rompe el ciclo while y finaliza el menú.
        break

    else:
        print("❌ Opción inválida. Ingrese un número del 1 al 4.\n")
# Cierra el cursor.
cursor.close()
# Cierra la conexión con MySQL.
conexion.close()
