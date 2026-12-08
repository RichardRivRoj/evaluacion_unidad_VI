def crear_inventario():
        inventario = {
            111:{
            "nombre":"dernier",
            "categoria":"cosmeticos",
            "precio":10,
            "cantidad":6,},
            222:{
            "nombre":"toblerone",
            "categoria":"dulces",
            "precio":5,
            "cantidad":20},
            333:{
            "nombre":"ultra",
            "categoria":"limpieza",
            "precio":2,
            "cantidad":10

            }
            
            
        }
        if len(inventario) < 3:
           raise ValueError("el inventario no puede ser menos de 3 productos")
        productos= ["nombre","categoria","precio","cantidad"]
        for codigo, datos in inventario.items():
            for producto in productos:
                if producto not in datos:
                    raise ValueError(f"el producto {codigo} no tiene {producto}")
        return inventario



def agregar_producto(inventario):
    try: 
        codigo= int(input("ingresa el codigo del producto: "))

        if codigo in inventario.keys():
            raise ValueError("el codigo ya existe")
        nombre= input("ingresa el nombre del producto: ")
        categoria= input("ingresa la categoria del producto: ")
        precio= float(input("ingresa el precio del producto: "))
        cantidad= int(input("ingresa la cantidad del producto: "))
    except ValueError as e:
        print(f"Error: {e}")
    if precio <= 0:
        raise ValueError("Error: el precio debe ser mayor a 0")
    if cantidad < 0:
        raise ValueError("Error: la cantidad no puede ser negativa")
    if not nombre or not categoria:
        raise ValueError("Error: el nombre y la categoria no pueden estar vacios")  
        return  
    inventario={
        "nombre":nombre,
        "categoria":categoria,
        "precio":precio,
        "cantidad":cantidad
    }
    inventario.update({codigo:inventario})
    print("producto agregado correctamente")

    return inventario 