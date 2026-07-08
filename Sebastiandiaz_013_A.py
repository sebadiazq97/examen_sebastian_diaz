def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if opcion >= 1 and opcion <= 4:
                return opcion
            else: 
                print("Debe seleccionar una opción válida!!")
                print("")
        except ValueError:
            print ("Debe seleccionar una opción válida!!")
            print ("")
            
def stock_marca(marca,productos,stock):
    marca_buscada = marca.strip().lower()
    total = 0
    for codigo, datos in productos.items():
        marca_guardada = datos[0].strip().lower()
        if marca_guardada == marca_buscada:
            total_unidades += stock[codigo][1]
            print(f"El total de unidades disponibles es: {total_unidades}")
            print()
            
def busqueda_precio(p_min, p_max, productos, stock):
    resultado = []
    for codigo , datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        if p_min <= precio <= p_max and unidades > 0:
            nombre = productos[codigo][0]
            resultado.append(f"{nombre}--{codigo}")
        
        if resultado:
            resultado.sort()
            print(f"Los productos encontrados son:{resultado}")
            
    
def actualizar_precio(modelo, p, productos, stock):
    modelo = modelo.upper()
    if modelo in productos:
        stock[modelo][0] = p
        return True
    
    
    

def main():
    #productos = {modelo: [marca, pantalla, RAM, disco, GB de DD, procesador, video], ...]
    
    productos = {'8475HD': ['HP', '15.6', '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
    '2175HD': ['lenovo', '14', '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
    'JjfFHD': ['Asus', '14', '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
    'fgdxFHD': ['HP', '15.6', '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
    'GF75HD': ['Asus', '15.6', '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
    '123FHD': ['lenovo', '14', '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
    '342FHD': ['lenovo', '15.6', '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
    'UWU131HD': ['Dell', '15.6', '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'], 
    }
    
    #stock = {modelo: [precio, stock], ...]
    stock = {'8475HD': ['387990','10'], '2175HD': ['327990','4'], 'JjfFHD': ['424990','1'],
    'fgdxFHD': ['664990','21'], '123FHD': ['290890','32'], '342FHD': ['444990','7'],
    'GF75HD': ['749990','2'], 'UWU131HD': ['349990','1'], 'FS1230HD': ['249990','0']
    }
    
    while True:
        
        print ("*** MENU PRINCIPAL ***")
        print("1. Stock marca.")
        print("2. Búsqueda por precio.")
        print("3. Actualizar precio.")
        print("4. Salir.")
        
        opcion = leer_opcion()
        
        if opcion == 1:
            marca = input("Ingrese la marca a consultar: ")
            stock_marca(marca,productos,stock)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese prcio minino: "))
                    p_max = int(input("Ingrese precio maximo: "))
                    if p_min >= 0 and p_max >= 0:
                        busqueda_precio(p_min,p_max,productos,stock)
                        break
                    else:
                        print("valores fuera de rango, intente nuevamente")
                except ValueError:
                        print("Debe ingresar valores enteros!!")
                        
            
        elif opcion == 3:
            while True:
                codigo = input("Ingrese modelo del producto: ")
                while True:
                    try:
                        nuevo_precio = int(input("ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        else: 
                            print ("El precio debe ser mayor a 0")
                    except ValueError:
                        print("Debe de ingresar un valor entero.")
                        
                    if actualizar_precio(codigo,nuevo_precio,productos,stock):
                        print("Precio actualizado!!")
                    else:
                        print("El modelo no existe")
                        
                    continuar = input("Dsea actualizar otro precio(s/n)?")
                    if continuar.lower()!= "s":
                        break
            
        elif opcion == 4:
            print("Programa finalizado.")
            break
        

main()
