# Importamos el archivo del sistema
import ferreteria
import pwinput

usuario_correcto = "carlits"
contrasena_correcta = "guapo"

while True:
    usuario = input("Ingrese usuario: ")
    contrasena = pwinput.pwinput("Ingrese contraseña: ",'*')

    if usuario == usuario_correcto and contrasena == contrasena_correcta:
        print("Login correcto. Bienvenido al sistema.")

        # Aquí se inicia el archivo biblioteca
        ferreteria.iniciar_sistema()
        break

    else:
        print("Usuario o contraseña incorrectos. Intente de nuevo.\n")
