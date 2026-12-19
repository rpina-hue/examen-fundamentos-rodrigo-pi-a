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

def validar_electrica(es_electrica):
    valor=es_electrica.strip().lower()
    return valor== "s" or valor=="n"

def validar_precio(precio):
    return isinstance (precio, int) and precio >0

def validar_unidades(unidades):
    return isinstance (unidades , int) and unidades >=0

def agregar_herramienta(herramientas,bodega,codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidades):
    if buscar_codigo(herramientas, codigo) or buscar_codigo(bodega,codigo):
        return False
    herramientas[codigo]=[nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidades]
    bodega[codigo]=[precio,unidades]
    return True

def eliminar_herramienta(herramientas,bodega,codigo):
    if buscar_codigo(herramientas,codigo):
        del herramientas[codigo]
        if buscar_codigo(bodega,codigo):
            del bodega[codigo]
        return True
    return False

def principal():
    herramientas={
        'h001':['taladro percutor','electrica','taladro','bosch','alemania',True],
        'h002':['martillo carpintero','manual','martillo','stanley','USA',True],
        'h003':['sierra circular','electrica','sierra','DeWalt','usa',True],
        'h004':['nivel laser','medicion','nivel','leica','suiza',True],
        'h005':['juego llaves','manual','llave','tramontina','brazil',False],
        'h006':['lijadora orbital','electrica','lijadora','makita','japon',True]
    }
    bodega={
        'h001':[89990,8],
        'h002':[12990,15],
        'h003':[149990,3],
        'h004':[199990,0],
        'h005':[34990,6],
        'h006':[79990,4]
    }

    while True:
        mostrar_menu()
        opcion=leer_opcion

        if opcion==1:
            categoria=input("ingrese la categoria a buscar: ")
            unidades_categoria(herramientas,bodega,categoria)
        elif opcion==2:
            while True:
                try:
                    p_min=int(input("ingrese el precio minimo: "))
                    p_max=int(input("ingrese el precio maximo: "))
                    if p_min <=0 or p_max <=0:
                        print("los precios deben ser mayores a 0")
                    else:
                        break
                except ValueError:
                    print("debe ser numeros enteros")
            busqueda_precio
        elif opcion==3:
            while True:
                try:
                    precio_nuevo=int(input("ingrese el precio nuevo: "))
                    if precio_nuevo <=0:
                        print("el precio debe ser mayor a 0")
                    else:
                        break
                except ValueError:
                    print("debe ingresar numeros enteros")
            actualizar_precio
        elif opcion==4:
            codigo=input("ingrese el codigo: ").strip().upper()
            if not validar_codigo:
                print("el codigo ingresado no cumple con los requisitos")
                continue
            nombre=input("ingrese el nombre: ")
            if not validar_nombre:
                print("el nombre no es valido")
                continue
            categoria=input("ingrese la categoria: ")
            if not validar_categoria:
                print("categoria no es valida")
                continue
            subcategoria=input("ingrese subcategoria: ")
            if not validar_subcategoria:
                print("subcategoria invalida")
                continue
            marca=input("ingrese la marca: ")
            if not validar_marca:
                print("marca invalida")
                continue
            pais_origen=input("ingrese el pais de origen: ")
            if not validar_pais:
                print("pais no valido")
                continue
            es_electrica=input("ingrese si la herramienta es electrica S/N: ").strip().upper()
            if not validar_electrica:
                print("debe contestar con una S o una N")
                es_electrica= True if es_electrica_str=="s" else False
            precio=int(input("ingrese el precio"))
            if not validar_precio:
                print("ingrese numeros enteros para el precio")
                continue
            unidades=int(input("ingresse las unidades: "))
            if not validar_unidades:
                print("debe ingresar un numero entero mayor a 0")
                continue
            if agregar_herramienta(herramientas,bodega,codigo,nombre,categoria,subcategoria,marca,pais_origen,es_electrica,precio,unidades):
                print("herramienta agregada")
            else:
                print("codigo ya existe")
        elif opcion==5:
            codigo=int(input("ingrese el codigo de herramienta a eliminar: ")).strip()
            if not validar_codigo:
                print("debe ingresar un codigo valido")
                continue
            pos=buscar_codigo(codigo)
            if pos != False:
                print("el codigo ingresado no existe")
            else:
                eliminado=codigo.pop(pos)
                print("herramienta eliminada")
        elif opcion==6:
            print("programa finalizado")
        break



