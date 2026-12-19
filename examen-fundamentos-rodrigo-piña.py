herramientas={
    'codigo':['nombre','categoria','subcategoria','marca','pais_origen','es_electrica']
}
bodega={
    'codigo':['precio','cantidad']
}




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

def unidades_categoria(herramientas,bodega,categoria):
    buscado=input("ingrese categoria a consultar: ").strip().upper()
    for i in range(len(herramientas)):
        if herramientas [i]['categoria'].upper()==buscado:
            contador= contador+1
        else:
            contador=contador+0
    print(f"el total de unidades disponibles es: {contador}")

def busqueda_herramientas(herramientas,bodega,p_min,p_max):
    try:
        p_min=int(input("ingrese precio minimo: "))
        if p_min <=0:
            print("el precio debe ser mayor de 0")
    except ValueError:
        print("ingrese un valor numerico mayor a 0")

    try:
        p_max=int(input("ingrese el precio maximo: "))
        if p_max <=0:
            print("el precio debe ser mayor a 0")
    except ValueError:
        print("ingrese un valor numerico mayor a 0")

    for i in (len(bodega)):
        if bodega[i]['precio'] >= p_min and bodega[i]['precio'] <= p_max and bodega[i]['unidades'] >0:
            print(f"")


def agregar_herramienta(herramientas,bodega,codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidad):
        while True:
            codigo=(input("ingrese el codigo de la herramienta: "))
            if codigo != " ":
                return codigo
            else:
                print(" no debe tener espacios en blanco ni estar vacio")        
            nombre=input("ingrese el nombre de la herramienta: ")
            if nombre !=" ":
                return nombre
            else:
                print("no debe estar en blanco ni tener espacios")
            categoria=input("ingrese la categoria: ")
            if categoria != " ":
                print(" no debe estar vacio ni tener espacios en blanco")
            subcategoria= input(" ingrese la subcategoria: ")
            if subcategoria !=" ":
                print
        
