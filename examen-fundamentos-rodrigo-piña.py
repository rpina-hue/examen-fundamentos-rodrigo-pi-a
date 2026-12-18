def mostrar_menu():
    print("========== menu principal ==========")
    print("1. Unidades por categoria")
    print("2. busqueda de herramientas por un rango de precio")
    print("3. actualizar precio de herramienta")
    print("4. agregar herramienta")
    print("5. eliminar herramienta")
    print(" 6. salir")

def leer_opcion():
    validar=False
    opcion=0
    while not validar:
        texto=input("ingrese su opcion ").strip()
        try:
            numero=int("ingrese su opcion ")
            if 1<= numero <=6:
                opcion=numero
                validar=True
            else:
                print("debe ingresar una opcion valida ")
        except ValueError:
            print("debe ingresar una opcion valida ")
    return opcion

