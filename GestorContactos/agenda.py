def menu():
    print("=== MI AGENDA ===")
    print("1. Añadir contacto")
    print("2. Ver contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")


contactos = []

def añadir_contacto():
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    email = input("Email ")

    contacto = {
        "nombre": nombre,
        "telefono" : telefono,
        "email" : email
    }

    contactos.append(contacto)
    print(f"contacto'{nombre}' añadido correctamente ")


def ver_contactos():
    if len(contactos) == 0:
        print("no tienes contactos en la agenda")
        return
    print("TUS CONTACTOS")
    for i, contacto in enumerate(contactos, start=1):
        print(f"{i}. {contacto['nombre']}  | {contacto['telefono']}  | {contacto['email']}")

while True:
    menu()
    opcion = input("Elige una opción: ")

    if opcion == "1":
        añadir_contacto()
    elif opcion =="2":    
        ver_contactos()
    elif opcion =="3":    
        print("Proximamente buscar contacto")    
    elif opcion =="4":    
        print("Proximamente eliminar contacto") 
    elif opcion == "5":
        print("Hasta luego!")
        break
    else:
        print("Opción no valida")