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