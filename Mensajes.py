from colorama import Fore, init, Style
init(autoreset=True)


def mostrar_exito(texto):
    print(Fore.GREEN + Style.BRIGHT + f"{texto}") 

def mostrar_error(texto):
    print(Fore.RED + Style.BRIGHT + f"{texto}")

def mostrar_aviso(texto):
    print(Fore.YELLOW + Style.BRIGHT + f"{texto}")

def mostrar_titulo(texto):
    print()
    print(Fore.MAGENTA + Style.BRIGHT + f"=== {texto} ===")