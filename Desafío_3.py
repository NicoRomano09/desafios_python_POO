#3. Producto. 
"""
Crea una clase Producto con los siguientes atributos: Nombre, Precio
y Stock siendo obligatorios sólo los atributos Nombre y Precio. El Stock debe
comenzar con 0. Define métodos para actualizar el stock, para calcular el total
del inventario y para ver los datos. Además, escribe una aplicación de consola
que permita al usuario: 1- actualizar el stock y 2- calcular inventario hasta que
decida detenerse. Al finalizar deberá mostrar los datos del producto, stock e
inventario final.
"""

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
        self.stock = 0
    
    def actualizar_stock(self, cantidad):
        self.stock += cantidad
        print(f"El stock ha sido actualizado. Cantidad actual: {self.stock}")
    
    def calcular_el_total(self):
        print(f'El valor total del inventario es: {self.stock * self.precio}')
    
    def mostrar_datos(self):
        print(f"Detalles del Producto \n Nombre: {self.nombre} \n Precio: {self.precio} \n Stock: {self.stock} \n Total en Inventario: {self.stock * self.precio}")

def actualizar_inventario():                
    print("Bienvenido al menu de Control de Stock")
    nombre = input("Ingrese nombre del producto: ")
    precio = int(input("Ingrese el precio del producto: "))
    productos = Producto(nombre, precio)
    opcion = []
    while True:
        opcion = input("\nIngrese 1 para actualizar el stock. \nIngrese 2 para ver el valor total del inventario. \nIngrese 3 para mostrar datos y finalizar. \nOpcion: ")
        if opcion == "1":
            cantidad = int(input("Ingrese modificación de stock: "))
            productos.actualizar_stock(cantidad)
            
        elif opcion == "2":
            productos.calcular_el_total()
        
        elif opcion == "3":
            productos.mostrar_datos()
            print("Saliendo!")
            break

        else:
            print("Opcion no valida intentelo de nuevo.")
            
if __name__ == "__main__":
    actualizar_inventario()
    