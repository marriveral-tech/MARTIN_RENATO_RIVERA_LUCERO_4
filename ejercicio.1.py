

def validarApodo(apodoMascota):
    return len(apodoMascota.strip()) > 0

def validarMeses(mesesMascota):
    return mesesMascota >= 2

def validarTemperaturaMascota(temperaturaMascota):
    return temperaturaMascota > 30.0





def mostrarMenu():
    print("\n========= Menú principal ========")
    print("1. Registrar mascota")
    print("2. Consultar mascota")
    print("3. Dar de baja mascota")
    print("4. Actualizar estado")
    print("5. Listar mascotas")
    print("6. Salir")
    print("=====================================")

def leerOpcionMenu():
    opcionMenu = 0
    while opcionMenu < 1 or opcionMenu > 6:
        try:
            opcionMenu = int(input("Ingrese una opción (1-6): "))
            if opcionMenu < 1 or opcionMenu > 6:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
    return opcionMenu





def registrarMascotas(listaMascotas):
    apodoMascota = input("Ingrese el apodo de la mascota: ")
    if not validarApodo(apodoMascota):
        print("Error: El apodo no puede estar vacío ni ser solo espacios en blanco.")
        return

    try:
        mesesMascota= int(input("Ingrese la edad de la mascota (en meses): "))
    except ValueError:
        print("Error: Los meses debe ser un número entero.")
        return

    if not validarMeses(mesesMascota):
        print("Error: Los meses deben ser un número entero mayor o igual a 2.")
        return

    try:
        temperaturaMascota = float(input("Ingrese la temperratura de la mascota (°C): "))
    except ValueError:
        print("Error: La temperatura debe ser un número decimal.")
        return



    mascota = {

        "apodo": apodoMascota,
        "meses": mesesMascota,
        "temperatura": temperaturaMascota,
        "vacunado": False
    }

    listaMascotas.append(nuevaMascota)
    print(f"Mascota '{apodoMascota}' registrada exitosamente.")




def buscar_Mascota(listaMascotas, apodoBuscado):
    for indicePosicion in range(len(listaMascotas)):
        if listaMascotas[indicePosicion]["apodo"] == apodoBuscado:
            return indicePosicion
    return -1



def actualizarEstado(listaMascotas):
    for registroMascota in listaMascotas:
        if registrarMascotas["temperatura"] <= 30.5:
            registroMascota["vacunado"] = True
        else:
            registroMascota["vacunado"] = False



def listaMascota(listaMascotas):
    actualizarEstado(listaMascotas)
    print("\n=== REGISTRO DE MASCOTAS ===")
    if len(listaMascotas) == 0:
        print("No hay mascotas registradas.")
        return


    for registroMascota in listaMascotas:

        estadoTexto = "VACUNADO" if registroMascota["vacunado"] else "PENDIENTE VACUNA"
        print(f"Nombre: {mascota['nombre']}")
        print(f"Edad: {mascota['edad']}")
        print(f"Peso: {mascota['peso']}")
        print(f"Estado: {estado}")
        print("********************************************")
    