def validar_texto (texto):
    if len(texto.strip()) < 0:
        return True
    else:
        return False

def validar_precio(precio):
    try:
        if precio >= 0:
            return True
        else:
            return False
    except ValueError:
        print("ingrese un digito valido")

def validar_unidades (unidades):
    try:
        if unidades >= 0:
            return True
        else:
            return False
    except ValueError:
        print("ingrese un digito valido ")
    
    
def buscar_codigo(codigo,diccionario):
    codigo_normal = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_normal:
            return True
    return False


def obtener_clave_real(codigo,diccionario):
    codigo_normal = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_normal:
            return clave
    return None

def unidades_categoria (herramientas, categoria , bodega):
    categoria_buscada = categoria.strip().lower()
    total_unidades = 0
    for codigo, datos in herramientas.items():
        if datos[1].lower() == categoria_buscada:
            total_unidades += bodega[codigo][1]
    print(f"las unidades disponibles son {total_unidades}")

def busqueda_herramientas ():
    print("esta funcio no la hice")

def actualizar_precio(bodega,codigo,nuevo_precio):
    print("esta funcion no la hice")

def agregar_herramienta(codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio, unidades):
    print("este no lo hice profesor")

def eliminar_herramienta(codigo, herramientas,bodega ):
    if buscar_codigo(codigo, herramientas):
        clave_real = obtener_clave_real(codigo, herramientas)
        del herramientas [clave_real]
        del bodega[clave_real]
        return True
    return False


def mostrar_menu():
    print("MENU ")
    print("1. unidades por categoria")
    print("2. busqueda de herramientas por rango de precio")
    print("3. actualizar precio herramientas")
    print("4. agregar herramientas ")
    print("5. eliminar herramienta")
    print("6 salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion del 1 al 6: "))
            if opcion >=1 and opcion <= 6:
                return opcion
            else:
                break
        except ValueError:
            print("ingrese un digito valido")

def main():
    herramientas = {
        "H001" : ["taladro percutor", "electrica", "taladro", "bosch", "alemania", True],
        "H002" : ["martillo carpintero", "manual", "martillo", "stanley", "USA", False,],
        "H003" : ["sierra circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004" : ["nivel laser", "medicion", "nivel", "Leica", "suiza", True],
        "H005" : [ "juego llaves", "manual", "llave", "Tramontina", "brasil", False],
        "H006" : ["lijadora orbital","electrica", "lijadora", "Makita", "japon", True]
}

    bodega = {
        "H001" : [89990,8],
        "H002" : [12990, 15],
        "H003" : [149990, 3],
        "H004" : [199990, 0],
        "H005" : [34990, 6],
        "H006" : [79990, 4]

}
    opcion = 0
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 6:
            print("programa finalizado")
            break

        if opcion == 1:
            categoria = input("ingrese la categoria de la herramienta que desea buscar: ")
            unidades_categoria (herramientas,categoria , bodega)
        
        elif opcion == 2:
            while True:
                try:
                    precio_minimo = float(input("ingrese el precio minimo de la herramienta: "))
                    precio_maximo = float(input("ingrese el precio maximo de la herramienta: "))
                    if precio_minimo < 0 or precio_maximo < 0 or precio_minimo >precio_maximo:
                        print("error debe ingresar un numero entero mayor a 0 y su precio minimo no puede ser mayor que su precio maximo ")
                    else:
                        break
                except ValueError:
                    print("ingrese un valor correcto")
            busqueda_herramientas (precio_minimo, precio_maximo, herramientas, bodega)
        
        elif opcion == 3:
            continuar = "s"
            while continuar == "s":
                codigo = input("ingrese precio del producto: ")
                while True:
                    precio = input("ingrese un nuevo precio")
                    if validar_precio(precio):
                        nuevo_precio = float(precio)
                        break
                    else:
                        print("error el precio debe ser mayor a 0 ")

                if actualizar_precio (codigo, nuevo_precio,bodega):
                    print("precio actualizado")
                else:
                    print("el codigo de la herramienta no existe")
                while True:
                    respuesta = input("desea actualizar otro precio?: ").strip().lower()
                    if respuesta == "S" or respuesta == "N":
                        continuar = respuesta
                        break
                    else:
                        print("debe ingresar S o N")
                
        elif opcion == 5:
            codigo = input("ingrese el codigo de la herramienta que desea borrar")
            if eliminar_herramienta(codigo, herramientas, bodega):
                print("producto eliminado")
            else:
                print("la herramienta no se ha encontrado")


        elif opcion == 6:
            print("programa finalizado")
    
main()
                        

