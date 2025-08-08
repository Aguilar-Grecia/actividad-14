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
