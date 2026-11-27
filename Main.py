from colorama import Fore, init, Style
from Base_de_datos import crear_tabla
from CRUD import registrar_producto, ver_productos, actualizar_producto, eliminar_producto, reporte_stock, buscar_producto
from Mensajes import mostrar_error
from Configuraciones import registrar_log

init(autoreset=True)

def mostrar_menu():
    print()
    print(Fore.CYAN + Style.BRIGHT + "==================================")
    print(Fore.CYAN + Style.BRIGHT + "       SISTEMA DE INVENTARIO      ")
    print(Fore.CYAN + Style.BRIGHT + "==================================")
    print(Fore.WHITE + "1. Registrar producto")
    print("2. Ver productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Productos bajo stock")
    print("6. Buscar producto")
    print("S. Salir")

def main():
    crear_tabla()

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip().upper()
        if opcion == "S":
            registrar_log("INFO", "Programa finalizado.")
            print(Fore.MAGENTA + Style.BRIGHT + "¡Hasta luego!")
            break
        elif opcion == "1":
            registrar_producto()
        elif opcion == "2":
            ver_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":    
            reporte_stock()
        elif opcion == "6":
            buscar_producto()
        else:
            mostrar_error("Opción inválida. Probá de nuevo.")

if __name__ == "__main__":
    main()