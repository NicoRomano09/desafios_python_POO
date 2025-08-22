#8. Compra de Productos. 
"""
Escribe un programa de consola para gestionar la
compra de productos. Cada producto se define por: id (autoincremental),
nombre, caducidad y precio que estará sujeto a la la fecha de caducidad como
sigue:
● Si le quedan entre 3 y 5 días, se reduce un 40%
● Si le quedan menos de 3 dias, se reduce un 70%
● No se podrán vender productos vencidos.
"""

class Producto:
    _contador_id = 0
    productos = []
    
    def __init__(self, nombre, caducidad, precio):
        Producto._contador_id += 1
        self.id = Producto._contador_id 
        self.nombre = nombre
        self.caducidad = caducidad
        self.precio = precio
        Producto.productos.append(self)
        
    def consultar_productos(self):
            print(f'\nDetalles del producto: \nID: {self.id} \nNombre: {self.nombre} \nCaducidad: {self.caducidad} \nPrecio Regular: {self.precio}')
   
    def consultar_precio(self):
        if self.caducidad > 5:
            print(f'\nPrecio del Producto: {self.precio}')
        elif self.caducidad >= 3 and self.caducidad <= 5:
            resultado = self.precio * 0.60
            print(f'\nEl producto tiene un descuento del 40%. Precio con descuento: ${resultado}')
        elif self.caducidad < 3 and self.caducidad > 0:
            resultado = self.precio * 0.30
            print(f'\nEl producto tiene un descuento del 70%. Precio con descuento: ${resultado}')
        elif self.caducidad == 0:
            print(f'\nEl producto no se puede comprar, se vencio')
        else:
            print("\nPor cuestiones de seguridad, no puede comprar el producto. Causa: Fecha de caducidad desconocida o incorrecta.")
            
def menu_compra():
    print("Bienvenido al Mercado")
    producto = None
    while True:
        opcion = input("\nElija una opcion \n1. Añadir Producto \n2. Consultar Detalles del Producto \n3. Consultar Precio \n4. Salir  \nOpción: ")
        if opcion == "1":
            try:
                nombre = input("Ingrese nombre del producto: ")
                caducidad = int(input("Ingrese su caducidad: "))
                if caducidad < 0:
                    print("La caducidad no puede ser negativa")
                    continue
                precio = abs(int(input("Ingrese su precio: ")))
                producto = Producto(nombre, caducidad, precio)    
            except ValueError:
                print("Datos del producto ingresador erroneamente. Intentelo de nuevo.")

        elif opcion == "2":
            if producto:
                for product in Producto.productos:
                    product.consultar_productos()
            else:
                print("\nPrimero debe ingresar un producto.")
        elif opcion == "3":
            if producto:
                producto.consultar_precio()
            else:
                print("\nPrimero debe ingresar un producto.")
        
        elif opcion == "4":
            print("Muchas gracias por consultar.")
            break
        
        else:
            print("No ingreso una opción válida. Intentelo nuevamente.")
                
if __name__ == "__main__":
    menu_compra()                