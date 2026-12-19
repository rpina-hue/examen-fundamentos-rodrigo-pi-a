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
    buscado=categoria.strip().upper()
    total_herramientas=0
    for codigo,datos in herramientas.items():
        if datos[1].strip().lower()== buscado:
            if codigo in bodega:
                total_herramientas=total_herramientas+1
            print(f"el total de unidades disponibles es: {total_herramientas}")

def busqueda_precio(herramientas,bodega,p_min,p_max):
    encontrados=[]
    for codigo,datos_bodega in bodega.items:
        precio=datos_bodega[0]
        unidades=datos_bodega[1]
        if p_min <= precio <=p_max and unidades >0:
            if codigo in herramientas:
                nombre=herramientas[codigo][0]
                encontrados.append(f"{nombre}  {codigo}")
    if encontrados:
        encontrados.sort()
        for item in encontrados:
            print(item)
    else:
        print("no hay herramientas en este rango de precio")

def buscar_codigo(diccionario,codigo):
    for clave in diccionario:
        if clave==codigo:
            return True
        return False

def actualizar_precio(bodega,codigo,precio_nuevo):
    if buscar_codigo(bodega,codigo):
        bodega[codigo][0]=precio_nuevo
        return True
    return False

def validar_codigo(codigo):
    return codigo.strip() != " "

def validar_nombre(nombre):
    return nombre.strip() != " "

def validar_categoria(categoria):
    return categoria.strip() !=" "

def validar_subcategoria(subcategoria):
    return subcategoria.strip() !=" "

def validar_marca(marca):
    return marca.strip() !=" "

def validar_pais(pais_origen):
    return pais_origen.strip() !=" "

def validar_

def agregar_herramienta(herramientas,bodega,codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidad):



