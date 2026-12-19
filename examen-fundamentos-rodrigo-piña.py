def mostrar_menu():
    print("========== menu principal ==========")
    print("1. Unidades por categoria")
    print("2. busqueda de herramientas por un rango de precio")
    print("3. actualizar precio de herramienta")
    print("4. agregar herramienta")
    print("5. eliminar herramienta")
    print(" 6. salir")
    print("====================================")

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

def unidades_categoria(herramientas,buscado):
    buscado=input("ingrese categoria a consultar: ").strip().upper()
    for i in range(len(herramientas)):
        if herramientas [i]['categoria'].upper()==buscado:
            contador= contador+1
        else:
            contador=contador+0
    print(f"el total de unidades disponibles es: {contador}")

def busqueda_herramientas(bodega,precio):
    try:
        precio_min=int(input("ingrese precio minimo: "))
        if precio_min <=0:
            print("el precio debe ser mayor de 0")
    except ValueError:
        print("ingrese un valor numerico mayor a 0")

    try:
        precio_max=int(input("ingrese el precio maximo: "))
        if precio_max <=0:
            print("el precio debe ser mayor a 0")
    except ValueError:
        print("ingrese un valor numerico mayor a 0")

