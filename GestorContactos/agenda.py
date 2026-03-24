
import json

ARCHIVO = "contactos.json"

def cargar_contactos():
    try:
        with open(ARCHIVO, "r") as f:
            return json.load(f)
    except FileNotFoundError:   
        return []


def guardar_contactos():
    with open(ARCHIVO, "w") as f:
        json.dump(contactos, f)

def vaciar_contactos():
    print("¿Estás seguro de que quieres borrar toda la agenda? (s/n)")
    respuesta = input()
    if (respuesta == "s"):
        contactos.clear()
        guardar_contactos()
        print("Agenda vaciada correctamente")
    else:
        print("Operación cancelada") 


def menu():
    print("=== MI AGENDA ===")
    numero_contactos = len(contactos)
    print(f"Número de contactos {numero_contactos}")
    print("1. Añadir contacto")
    print("2. Ver contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Vaciar contactos")
    print("6. Salir")


contactos = cargar_contactos()

# Añadir contactos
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
    guardar_contactos()
    print(f"contacto'{nombre}' añadido correctamente ")

# Ver contactos

def ver_contactos():
    if len(contactos) == 0:
        print("no tienes contactos en la agenda")
        return
    
    contactos.sort(key=lambda contacto: contacto['nombre'])

    print("TUS CONTACTOS")
    for i, contacto in enumerate(contactos, start=1):
        print(f"{i}. {contacto['nombre']}  | {contacto['telefono']}  | {contacto['email']}")


# Buscar contactos


def buscar_contactos():
    busqueda = input("Busca por nombre, telefono o email: ")

    for contacto in contactos:
        if contacto['nombre'].lower() == busqueda.lower() or contacto['telefono'] == busqueda or contacto['email'] == busqueda:
            print(f"Nombre:  {contacto['nombre']}")
            print(f"Teléfono:  {contacto['telefono']}")
            print(f"Email:  {contacto['email']}")
            return          
    print(f"No se encontró ningún contacto con el nombre '{busqueda}'")        


# Eliminar contactos    


def eliminar_contactos():
    nombre = input("¿Que contacto desea eliminar?")
    for contacto in contactos:
        if contacto['nombre'].lower() == nombre.lower():
            contactos.remove(contacto)
            guardar_contactos()
            print(f"contacto '{nombre}' eliminado correctamente")        
            return
    print(f"No se encontró ningún contacto con el nombre '{nombre}'")

# Menú    
while True:
    menu()
    print("Mi agenda")
    
    opcion = input("Elige una opción: ")

    if opcion == "1":
        añadir_contacto()
    elif opcion =="2":    
        ver_contactos()
    elif opcion =="3":    
        buscar_contactos()
    elif opcion =="4":    
        eliminar_contactos()
    elif opcion =="5":    
        vaciar_contactos()
    elif opcion == "6":
        print("Hasta luego!")
        break
    else:
        print("Opción no valida")