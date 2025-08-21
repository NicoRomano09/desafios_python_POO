#5. Kilometraje Recorrido. 
""" 
Crea una clase vehículo que permita llevar el kilometraje
recorrido. Agrega atributos para definir color, marca, modelo y patente del
vehículo y métodos para: 1- conducir el auto (debe aceptar la cantidad de
kilómetros y sumarlo al kilometraje recorrido) y 2- muestre en pantalla los datos
del vehículo y el correspondiente kilometraje. Además, escribe una aplicación
de consola que permita al usuario conducir varios kilómetros y mostrar el
kilometraje actual hasta que decida detenerse. Al finalizar deberá mostrar los
datos del vehículo y el kilometraje recorrido.
"""

class Vehiculo:
    def __init__(self, marca, modelo, patente, color):
        self.marca = marca
        self.modelo = modelo
        self.patente = patente
        self.color = color
        self.kilometraje_recorrido = 0
        
    def conducir_auto(self, kilometros):
        if isinstance(kilometros, int) and kilometros > 0:
            self.kilometraje_recorrido += kilometros
            print(f"La cantidad de kilometros recorridos es: {self.kilometraje_recorrido}")
        else:
            print("No ingreso un numero valido para sumar o no es un numero. Intentelo de nuevo.")
            
    def mostrar_datos(self):
        print(f"Datos del Auto \nMarca: {self.marca} \nModelo: {self.modelo} \nPatente: {self.patente} \nColor: {self.color} \nCantidad de Kilometros recorridos: {self.kilometraje_recorrido} kms")
        
def menu_de_viaje():
    print("Bienvenido")
    auto = Vehiculo("VolksWagen", "Gol Power", "GIX051", "Gris")
    opcion = []
    while True:
        opcion = input("Ingrese: \n1. Conducir \n2. Ver detalles del viaje y finalizar \nOpción: ")
        if opcion == "1":
            try:
                kilometros = int(input("Ingrese kms recorridos para asignar al total de su viaje: "))
                auto.conducir_auto(kilometros)
            except ValueError:
                print("Debe ingresar un numero entero para asignar a su kilometraje. Intentelo de nuevo.")
        
        elif opcion == "2":
            auto.mostrar_datos()
            break
        
        else:
            print("No ingreso una opcion valida. Intentelo de nuevo.")
            
if __name__ == "__main__":
    menu_de_viaje()
            