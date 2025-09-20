import os 
import time

informacion_usuarios = []


def titulo(texto):
    os.system("cls")
    print("*"*50,"\n"," "*13,texto)
    print("*"*50)

def ingreso_informacion():
    while True:
        os.system("cls")
        titulo("Ingresar Usuario")
        print("Ingrese su nombre:")
        nombre = input("=> ")
        print("Ingrese su edad:")
        edad = input("=> ")
        
        info = {
            "nombre" : nombre,
            "edad" : edad
        }
        informacion_usuarios.append(info)
        
        print("Desea ingresar otro usuario? s/n ")
        r = input("=> ")
        if r == "s":
            pass
        else:
            break

def consulta_informacion():
    while True:
        os.system("cls")
        titulo("Consulta de Usuarios")
        if len(informacion_usuarios) != 0:
            for user in informacion_usuarios:
                print(f"------------")
                print(f"Nombre: {user['nombre']}")
                print(f"Edad: {user['edad']}")
                print(f"------------")
                
            input("Presione enter para volver...")
            break
        else:
            print("NO HAY USUARIOS REGISTRADOS")
            input("Presione enter para volver...")
            break

def menu():
    while True:
        titulo("Gestion de Usuarios")
        print("Ingrese un numero dependiendo de lo que quiera\nhacer:\n1 => Consultar Usuarios\n2 => Ingresar Usuario\n0 => Salir\n")
        r = input("=> ")
        match r:
            case "1":
                consulta_informacion()
            case "2":
                ingreso_informacion()
            case "0":
                os.system("cls")
                print("Saliendo del programa...")
                time.sleep(3)
                os.system("cls")
                break


menu()