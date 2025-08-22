#7. Expocoches. 
"""
Escribe un programa de consola para gestionar la venta de
entradas (no numeradas) de Expocoches que tiene 3 zonas, la sala principal
con 1000 entradas disponibles, la zona de compra-venta con 200 entradas
disponibles y la zona vip con 25 entradas disponibles. Hay que controlar que
existen entradas antes de venderlas.
Define las clase Zona con sus atributos y métodos correspondientes y crea un
programa de consola que permita vender las entradas.
El menú del programa debe ser el siguiente: 1- Mostrar número de entradas
libres,
2- Vender entradas y 3- Salir
Cuando elegimos la opción 2, se nos debe preguntar para qué zona queremos
las entradas y cuántas queremos. Lógicamente, el programa debe controlar que
no se puedan vender más entradas de la cuenta.
"""

class Zona:
    def __init__(self):
        self.entradas_salaPrincipal = 1000
        self.entradas_compra_venta = 200
        self.zona_vip = 25
    
    def entradas_libres(self):
        print(f"\nLa cantidad de entradas disponibles es: {self.entradas_salaPrincipal + self.entradas_compra_venta + self.zona_vip}")
        print(f"\nDetalles de Entradas Disponibles: \nSala Principal: {self.entradas_salaPrincipal} \nCompra-Venta: {self.entradas_compra_venta} \nZona Vip: {self.zona_vip}")
    
    def vender_sala_principal(self, venta):
        if isinstance(self.entradas_salaPrincipal, int) and (self.entradas_salaPrincipal - venta) >= 0:
            self.entradas_salaPrincipal -= abs(venta)
            print("\nVenta Exitosa")
        else:
            print("\nNo quedan entradas disponibles para esa cantidad ingresada")
    
    def vender_compra_venta(self, venta):
        if isinstance(self.entradas_compra_venta, int) and (self.entradas_compra_venta - venta) >= 0:
            self.entradas_compra_venta -= abs(venta)
            print("\nVenta Exitosa")
        else:
            print("\nNo quedan entradas disponibles para esa cantidad ingresada")
            
    def vender_zona_vip(self, venta):
        if isinstance(self.zona_vip, int) and (self.zona_vip - venta) >= 0:
            self.zona_vip -= abs(venta)
            print("\nVenta Exitosa")
        else:
            print("\nNo quedan entradas disponibles para esa cantidad ingresada")
            
def menu_venta_entradas():
    print("Bienvenido a la EXPOCOCHES")
    expo = Zona()
    while True:
        opcion = input("\nSeleccione una opción: \n1. Mostrar numero de entradas disponibles \n2. Vender entradas \n3. Salir \nOpción: ")
        if opcion == "1":
            expo.entradas_libres()
        
        elif opcion == "2":
            while True:
                opcion = input("\nSeleccione una Zona: \n1. Zona Principal \n2. Zona Compra-Venta \n3. Zona Vip \n4. Volver atras \nOpción: ")
                if opcion == "1":
                    try:
                        cantidad = int(input("\nSeleccione la cantidad: "))
                        expo.vender_sala_principal(cantidad)
                    except ValueError: 
                        print("Debe ingresar un numero valido")
                elif opcion == "2":
                    try:
                        cantidad = int(input("\nSeleccione la cantidad: "))
                        expo.vender_compra_venta(cantidad)
                    except ValueError:
                        print("Debe ingresar un numero valido")
                elif opcion == "3":
                    try:
                        cantidad = int(input("\nSeleccione la cantidad: "))
                        expo.vender_zona_vip(cantidad)
                    except ValueError:
                        print("Debe ingresar un numero valido")
                elif opcion == "4":
                    break
                
                else:
                    print("\nOpción no valida. Intentelo de nuevo.\n")
        
        elif opcion == "3":
            print("Muchas gracias. Saliendo.")
            break
            
if __name__ == "__main__":
    menu_venta_entradas()
