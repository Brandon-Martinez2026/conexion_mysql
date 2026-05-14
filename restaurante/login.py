# Importamos el archivo del sistema
import restaurante

usuario_correcto = "admin"
contrasena_correcta = "1234"

while True:
    usuario = input("Ingrese usuario: ")
    contrasena = input("Ingrese contraseña: ")

    if usuario == usuario_correcto and contrasena == contrasena_correcta:
        print("Login correcto. Bienvenido al sistema.")

        # Aquí se inicia el archivo biblioteca
        restaurante.iniciar_sistema()
        break

    else:
        print("Usuario o contraseña incorrectos. Intente de nuevo.\n")
