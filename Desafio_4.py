#4. Cuenta Bancaria. 
""" 
Crea una clase CuentaBancaria con los siguientes atributos
obligatorios: número de cuenta, nombre y apellido. El saldo debe comenzar con
100.000. Agrega e implementa métodos para: 1- depositar (debe aceptar un
valor entero y sumarlo al saldo), 2- retirar (debe aceptar un valor entero y
restarlo al saldo sólo si hay dinero suficiente para retirar en la cuenta) y 3- ver
saldo. Además, escribe una aplicación de consola que permita al usuario
depositar, retirar o ver saldo hasta que decida detenerse. Al finalizar deberá
mostrar los datos de la cuenta y el saldo.
"""

class CuentaBancaria:
    def __init__(self, numero_de_cuenta, nombre, apellido):
        self.numero_de_cuenta = numero_de_cuenta
        self.nombre = nombre
        self.apellido = apellido
        self.saldo = 100000
        
    def depositar(self, cantidad):
        if isinstance(cantidad, int) and cantidad > 0:
            self.saldo += int(cantidad)
            print(f"Ingresaste dinero exitosamente: ${cantidad}.")

    def retirar(self, retiro):
        if isinstance(retiro, int) and retiro > 0:
            if self.saldo >= int(retiro):
                self.saldo += -abs(retiro)
                print(f"Retiraste dinero exitosamente: ${retiro}.")
        
            else:
                print("No hay dinero suficiente para retirar este monto.")
        else:
            print("Debe ingresar un numero entero.")
    
    def ver_saldo(self):
        print(f"Saldo restante en la cuenta: {self.saldo}.")
        
        
def menu_bancario():
    print("Cajero Automatico - Bienvenido")
    numero_de_cuenta = input("Ingrese su numero de cuenta: ")
    nombre = input("Ingrese nombre del titular: ")
    apellido = input("Ingrese apellido del titular: ")
    cuenta = CuentaBancaria(numero_de_cuenta, nombre, apellido)
    opcion = []
    while True:
        opcion = input("Seleccione una de las siguientes opciones para continuar. \n1. Depositar Dinero. \n2. Retirar Dinero \n3. Consultar Saldo en la cuenta. \n4. Salir \nSelección: ")
        if opcion == "1":
            try:
                valor_a_depositar = int(input("Ingrese monto a depositar (Solo permitido numeros enteros): "))
                cuenta.depositar(valor_a_depositar)
            except ValueError:
                print("Debe ingresar un numero entero.")
        
        elif opcion == "2":
            try:    
                valor_a_retirar = int(input("Ingrese monto a retirar (Solo permitido numeros enteros): "))
                cuenta.retirar(valor_a_retirar)
            except ValueError:
                print("Debe ingresar un numero entero.")
                
        elif opcion == "3":
            cuenta.ver_saldo()
            
        elif opcion == "4":
            cuenta.ver_saldo()
            print("Muchas gracias.")
            break
        
        else:
            print("Opción elegida no válida. Intentelo de nuevo.")
            
if __name__ == "__main__":
    menu_bancario()            
    