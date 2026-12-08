def crear_inventario():
    """"
    inicializa y retorna el inventario inicial del supermercado.
    Garantiza que se cumplan las estructuras de datos y restricciones solicitadas.
    """
    #1. Definicion del inventario inicial usando un diccionario de diccionario
    inventario_inicial = {
        "PROD001":{
            "nombre": "Harina pan",
            "categoria":"alimentos",
            "precio":1.89,
            "cantidad en stock":55
        
    },
        "PROD002":{
            "nombre":"pasta",
            "categoria":"alimentos",
            "precio":2.20,
            "cantidad en stock":26
            
        },
        "PROD003":{
            "nombre":"detergente",
            "categoria":"limpieza",
            "precio":2.89,
            "cantidad en stock":18
            
        }
    }
    
    # validaciones obligatorias
    try:
        #validar que el contenedor principal sea un diccionario o lista
        if not isinstance(inventario_inicial, (ditc,list)):
            raise ErrorEstructurainventario("el contenedor del inventario completo debe ser una lista o un diccionario.")
        
        #validar la cantidad minima de productos (minimo 3)
        if len(inventario_inicial)< 3:
            raise ErrorEstructuraInventario("El inventario debe contener al menos 3 productos iniciales.")
        
        #validar que cada producto sea una dupla o diccionario
        elementos_a_validar = inventario_inicial.values() if isinstance(inventario_inicial, dict) else inventario_inicial
        for producto in elementos_a_validar:
            if not isisntance (producto, (dict, tuple)):
                raise ErrorEstructuraInventario("cada producto individual debe ser representado po una tupla o diccionario.")
            
    except ErrorEstructuraInventario as error_detectado:
        # Si no cumple detenemos la ejecucion
        raise RuntimeError(f"Fallo en la validacion de reglas: {error_detectado}")
    
    return inventario_inicial


if __name__== "__main__":
    print("=========================================")
    print("   INICIALIZANDO SISTEMA DE INVENTARIO   ")
    print("=========================================")
    
    try:
        mi_inventario = crear_inventario()
        
        print("\n[EXITO] El inventario se ha creado y validado!\n")
        print("-----------------------------------")
        print(f"{'CODIGO':<10} | {'PRODUCTO':<20} | {'CATEGORIA':<15}| {'PRECIO':<8}| {'STOCK':<5}")
        print("-----------------------------------")
        
        for codigo, datos_producto in mi_inventario.items():
            print(
                f"{codigo:<10} | "
                f"{datos_producto['Nombre']:<20} | "
                f"{datos_producto['Categoria']:<15} | "
                f"{datos_producto['Precio']:<7.2f} | "
                f"{datos_producto['Cantidad en stock']:<5}"
            )
            Print("--------------------------------------------")
            
    except RuntimeError as error_sistema:
        print(f"\n[ERROR CRITICO] No se puedo incicializar el programa: {error_sistema}")
        
        
