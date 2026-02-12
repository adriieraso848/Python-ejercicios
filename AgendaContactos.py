Contactos = {}

def agregar_contacto():
    nombre = input("ingrese el nombre del contacto: ")
    telefono = input("ingrese el numero de telefono: ")
    correo = input("ingrese el correo: ")
    
    Contactos[nombre] = {"telefono": telefono, "correo": correo}
    print(f"contacto {nombre} agregado correctamente.")
    
def buscar_contacto():
    nombre = input ("ingrese el nombre del contacto a buscar")
    if nombre in Contactos:
        print(f"Contacto encontrado: {Contactos[nombre]['telefono']} y {Contactos[nombre['correo']]}") 
    else:
        print("Contacto no encontrado")
        
def eliminar_contacto():
    nombre = input("ingrese el nombre del contacto a eliminar: ")
    if nombre in Contactos: 
        del Contactos[nombre]
        print(f"Contacto {nombre} se ha eliminado: ")
    else:
        print("contacto no encontrado")

def eliminar_contacto ():
    nombre = input("Ingrese el nombre del contacto a eliminar: ")
    if nombre in Contactos:
       del Contactos[nombre]
       print(f"Contacto {nombre} se ha eliminado")
    else:
        print("contacto no encontrado")

def mostrar_contacto():
    if not Contactos:
        print("no hay contactos guardados")
    else:
        print("Lista contactos: ")
        for nombre, datos in Contactos.items():
            print(f"{nombre}, {datos["telefono"]} y {datos["correo"]}")
        print()

def menu():
    while True:
        print("--------------------")
        print("Gestor de contactos")
        print("1. Agregar contacto")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Mostrar contacto")
        print("5. Salir")
        print("--------------------")

        opcion = input("Elige una opcion (1-5)")

        match opcion:
            case "1":
                agregar_contacto()
            case "2":
                buscar_contacto
            case "3":
                eliminar_contacto
            case "4":
                mostrar_contacto
            case "5":
                print("saliendo del programa...")
                break
            case _:
                print("Opcion no valida, intente de nuevo")

menu()