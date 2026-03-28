import json

def cargar_usuarios():
     with open("usuarios.json", "r") as archivo:
          datos = json.load(archivo)
          return datos


usuarios = cargar_usuarios()

def guardar_usuarios(usuarios):
     with open("usuarios.json", "w") as archivo:
          json.dump(usuarios, archivo)


def ver_saldo(usuarios, nombre):
    encontrado = False
    for cliente in usuarios:
        if cliente["nombre"] == nombre:
             print(cliente["nombre"], "Su saldo es: ", cliente["saldo"])
             encontrado = True
    if not encontrado:
         print("Usuari no encontrado.") 
        


def depositar(usuarios, nombre, monto):
    encontrado = False
    for cliente in usuarios:
        if cliente["nombre"] == nombre:
            cliente["saldo"] += monto
            print("Deposito exitoso!")
            guardar_usuarios(usuarios)
            encontrado = True
    if not encontrado:
            print("Usuario no encontrado")

def retirar(usuarios, nombre, monto):
    encontrado = False
    for cliente in usuarios:
        if cliente["nombre"] == nombre:
            if monto >= cliente["saldo"]:
                print("Saldo insuficiente")
            else:
                cliente["saldo"] -= monto
                print("Retiro exitoso")
                guardar_usuarios(usuarios)
                encontrado = True
    if not encontrado:
            print("Usuario no encontrado")
            


nombre = input("Bienvenido a su aplicacion bancaria, por favor seleccione su nombre de usuario: ")

while True:
     print(f"Bienvenido {nombre}")
     print("1- Ver saldo")
     print("2- Deposito")
     print("3- Retiro")
     print("4- salir")

     opcion = int(input("Seleccione la operacion que desea realizar"))

     if opcion == 1:
          ver_saldo(usuarios, nombre)
     elif opcion == 2:
          try:
               monto = int(input("Ingrese el monto a depositar: "))
          except:
               print("Ingrese un valor numerico.")

          depositar(usuarios, nombre, monto)
     elif opcion == 3:
          try:
               monto =int(input("Seleccione el monto a retirar"))
          except:
               print("Seleccione un valor numerico")
          retirar(usuarios, nombre, monto)
     elif opcion == 4:
          print("Gracias por usar el programa")
          break
     else:
          print("seleccione una opcion del 1 al 4")