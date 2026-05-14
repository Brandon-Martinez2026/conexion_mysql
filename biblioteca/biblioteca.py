
import pyfiglet
from rich.console import Console

# Texto
titulo = pyfiglet.figlet_format("Brandon")
from colorama import init, Fore, Style

init()
print(Fore.BLUE + titulo + Style.RESET_ALL)
console = Console()
def iniciar_sistema():
# Incializar lista
    catalogo = []
    print("📋 Bienvenido al sistema de Libreria")
    # Iniciar bucle
    while True:
        # mostrar catalogo
        print("\nSeleccione una opcion: ")
        print("1️⃣ Agregar un libro")
        print("2️⃣ Eliminar un libro")
        print("3️⃣ Mostrar catalogo")
        print("4️⃣ Salir")
        # solicitar la opcion
        opcion = int(input("Ingresa la opcion que deseas: "))
        # Opcion 1
        if opcion == 1:
            nuevo_libro = input("📕 Ingresa el nombre del nuevo libro: ").strip()
            catalogo.append(nuevo_libro)
            print(f"✅ Libro ", nuevo_libro, " ha sido agregado exitosamente")
        # Opcion 2
        elif opcion == 2:
            eliminar_libro = input("Ingrese el nombre del libro a eliminar")
            if eliminar_libro in catalogo:
                catalogo.remove(eliminar_libro)
                print(f"🚮 libro '{eliminar_libro}'eliminado del catalogo.")
            else:
                print("⚠️ Error el libro no se encuentra en el catalogo")
        elif opcion == 3:
            if len(catalogo) == 0:
                print("El catalogo se encuentra vacio")
            else:
                print("\n📚 Catalogo de libros: ")
                for idx, libro in enumerate(catalogo, start=1):
                    print(f"{idx}. {libro}")
        elif opcion == 4:
            print("Gracias por usar el sistema 👋")
            break
        else:
            print("⚠️ Error opcion incorrecta")
