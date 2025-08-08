def quick_sort
participantes = []
def agregar_participante():
    while True:
        dorsal = input("Por favor, ingrese el número de dorsal: ")
        for p in participantes:
            if p['dorsal'] == dorsal:
                print("Este dorsal ya existe, por favor cambialo....")
                break
            else:
                nombre= input("Por favor ingresa el nombre completo del participante: ")
                edad= int(input("Por favor ingresa el edad: "))
                categorria= input("Por favor ingresa el categoria: ")
                participante ={
                    "dorsal" : dorsal,
                    "nombre" : nombre,
                    "edad" : edad,
                    "categoria" : categorria
                }
                participantes.append(participante)
                print ("El participante a sido agregado con exito.")
            continuar= input("¿Desea agregar a otro participante dentro del sistema de registro?")
            if continuar != 's':
                break
def mostrar_participantes(participantes):
    if not participantes:
        print("Lo siento, no hay participantes registrados aún para poder mostrar...")
    else:
        print("\n---LISTA DE PARTICIPANTES---")
        for p in participantes:
            print(f"Dorsal: {p['dorsal']}, Nombre: {p['nombre']}, Edad: {p['edad']}, Categoria: {p['categoria']}")
def main():
    participantes = []
    while True:
        print("\n---MENÚ DE OPCIONES---")
        print("1. Agregar participante: ")
        print("2. Mostrar participantes ordenados por nombre: ")
        print("3. Mostrar participantes ordenados por edad: ")
        print("4. Salir")
        opcion = input("Seleccione una opcion: ")