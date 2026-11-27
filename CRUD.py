
from colorama import Fore, init, Style
init(autoreset=True)
from Base_de_datos import ejecutar_consulta
from Mensajes import mostrar_aviso, mostrar_titulo, mostrar_exito, mostrar_error
from Validaciones import pedir_texto, pedir_entero, pedir_decimal, confirmar
from Configuraciones import registrar_log


# (READ)

def mostrar_tabla(productos):
    if not productos:
        mostrar_aviso("No hay productos para mostrar.")
        return

    encabezado = f"{'ID':<5}{'NOMBRE':<22}{'CANT.':<8}{'PRECIO':<12}{'CATEGORÍA':<16}DESCRIPCIÓN"
    print(Fore.MAGENTA + Style.BRIGHT + encabezado)
    print(Fore.MAGENTA + "-" * 85)

    for producto in productos:
        id, nombre, descripcion, cantidad, precio, categoria = producto
        print(Fore.WHITE + 
            f"{id:<5}{nombre[:20]:<22}{cantidad:<8}"
            f"${precio:<11.2f}{(categoria or '')[:14]:<16}{descripcion or ''}"
        )

    print(Fore.MAGENTA + "-" * 85)
    print(f"Total: {len(productos)} producto(s)")

def obtener_producto_por_id(id_producto):
    resultado = ejecutar_consulta(
        "SELECT * FROM productos WHERE id = ?", (id_producto,), traer_datos=True
    )
    return resultado[0] if resultado else None

def obtener_producto_por_nombre(nombre_producto):
    resultado = ejecutar_consulta(
        "SELECT * FROM productos WHERE nombre = ?", (nombre_producto,), traer_datos=True
    )
    return resultado if resultado else None

def obtener_producto_por_categoria(categoria_producto):
    resultado = ejecutar_consulta(
        "SELECT * FROM productos WHERE categoria = ?", (categoria_producto,), traer_datos=True
    )
    return resultado if resultado else None





def buscar_producto():
    

    while True:
            mostrar_titulo("BUSCAR PRODUCTO")
            print("1. Por ID")
            print("2. Por Nombre")
            print("3. Por Categoría")
            print("0. Volver al menu anterior")
            opcion = input("Elegí una opción: ").strip()
            if opcion == "0":
                break
            elif opcion == "1":
                id_producto = pedir_entero("ID del producto a buscar")
                producto = obtener_producto_por_id(id_producto)
                if producto is None:
                        mostrar_error(f"No existe un producto con ID {id_producto}.")
                        continue
                mostrar_tabla([producto])
            elif opcion == "2":
                nombre_producto = pedir_texto("Nombre del producto a buscar")
                productos = obtener_producto_por_nombre(nombre_producto)
                if productos is None:
                        mostrar_error(f"No existe un producto con el nombre {nombre_producto}.")
                        continue
                mostrar_tabla(productos)
            elif opcion == "3":
                categoria_producto = pedir_texto("Nombre de la categoría a buscar", obligatorio=False)
                productos = obtener_producto_por_categoria(categoria_producto)
                if productos is None:
                        mostrar_error(f"No existe un producto con la categoría {categoria_producto}.")
                        continue
                mostrar_tabla(productos)
            else:
                mostrar_error("Ingrese una opción válida.")


def reporte_stock():
    mostrar_titulo("PRODUCTOS BAJOS DE STOCK")
    cantidad_usuario = pedir_entero("Cantidad mínima de stock que desea buscar")
    productos = ejecutar_consulta("SELECT * FROM productos WHERE cantidad < ?",(cantidad_usuario,) , traer_datos=True)
    mostrar_tabla(productos)

# ( CREATE )

def registrar_producto():
    mostrar_titulo("REGISTRAR PRODUCTO")
    nombre = pedir_texto("Nombre")
    descripcion = pedir_texto("Descripción (opcional)", obligatorio=False)
    cantidad = pedir_entero("Cantidad")
    precio = pedir_decimal("Precio")
    categoria = pedir_texto("Categoría (opcional)", obligatorio=False)

    sql = """
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """
    filas = ejecutar_consulta(sql, (nombre, descripcion, cantidad, precio, categoria))
    if filas > 0:
        mostrar_exito(f"Producto '{nombre}' registrado correctamente.")
        registrar_log("INFO", f"Producto registrado: {nombre} (cant: {cantidad}, precio: {precio})")

def ver_productos():
    mostrar_titulo("LISTADO DE PRODUCTOS")
    productos = ejecutar_consulta("SELECT * FROM productos ORDER BY id", traer_datos=True)
    mostrar_tabla(productos)

# ( UPDATE )

def actualizar_producto():
    mostrar_titulo("ACTUALIZAR PRODUCTO")
    ver_productos()
    id_producto = pedir_entero("ID del producto a actualizar")
    producto = obtener_producto_por_id(id_producto)

    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}.")
        registrar_log("INFO", f"Producto con id {id_producto} no existe.")
        return

    _, nombre, descripcion, cantidad, precio, categoria = producto

    mostrar_aviso("Presioná Enter para mantener el valor actual.")
    nuevo_nombre = pedir_texto("Nombre", actual=nombre)
    nueva_descripcion = pedir_texto("Descripción", actual=descripcion or "")
    nueva_cantidad = pedir_entero("Cantidad", actual=cantidad)
    nuevo_precio = pedir_decimal("Precio", actual=precio)
    nueva_categoria = pedir_texto("Categoría", actual=categoria or "")

    sql = """
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """
    filas = ejecutar_consulta(sql, (nuevo_nombre, nueva_descripcion, nueva_cantidad, nuevo_precio, nueva_categoria, id_producto))
    if filas > 0:
        mostrar_exito("Producto actualizado correctamente.")
        registrar_log("INFO", f"Producto actualizado: ID {id_producto} ({nuevo_nombre})")

# ( DELETE )

def eliminar_producto():
    mostrar_titulo("ELIMINAR PRODUCTO")
    ver_productos()
    id_producto = pedir_entero("ID del producto a eliminar")
    producto = obtener_producto_por_id(id_producto)

    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}.")
        return

    mostrar_tabla([producto])
    if not confirmar("¿Seguro que querés eliminarlo?"):
        mostrar_aviso("Eliminación cancelada.")
        return

    filas = ejecutar_consulta("DELETE FROM productos WHERE id = ?", (id_producto,))
    if filas > 0:
        mostrar_exito("Producto eliminado correctamente.")
        registrar_log("WARNING", f"Producto eliminado: ID {id_producto} ({producto[1]})")