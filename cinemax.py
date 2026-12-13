
# ============================================================
# CINEMAX - SISTEMA DE RESERVAS DE CINE
# Version 1.0 - Programacion estructurada
# ============================================================


# ------------------------------------------------------------
# 1. DATOS DEL SISTEMA
# ------------------------------------------------------------

dias = [
    "Lunes", "Martes", "Miercoles", "Jueves",
    "Viernes", "Sabado", "Domingo"
]

peliculas = [
    "Resident Evil: Noche Ceror",
    "Avengers: Endgame (reestreno)",
    "Los Juegos del Hambre: Sinsajo Pt. 2",
    "Rápido y Furioso (reestreno)",
    "El Final"
]

horarios = [
    "2:00 PM",
    "2:30 PM",
    "3:00 PM",
    "3:30 PM",
    "4:00 PM",
    "4:30 PM",
    "5:00 PM",
    "5:30 PM",
    "6:00 PM",
    "6:30 PM",
    "7:00 PM",
    "7:30 PM",
    "8:00 PM",
    "8:30 PM",
    "9:00 PM",
]

formatos = ["Normal", "3D", "4DX", "CXC"]

precios = {
    "Normal": 250,
    "3D": 350,
    "4DX": 500,
    "CXC": 450
}

salas = [
    "Sala 1",
    "Sala 2",
    "Sala 3",
    "Sala 4",
    "Sala 5"
]


# ------------------------------------------------------------
# 2. CREAR MATRIZ DE ASIENTOS
# ------------------------------------------------------------

def crear_matriz():
    # crea la matrix de asientos con 5 filas y 6 columnas
    matriz = [["."] * 6 for i in range(5)]
    return matriz


# ------------------------------------------------------------
# 3. CREAR CARTELERA SEMANAL
# ------------------------------------------------------------

def crear_cartelera():

    cartelera = {}

    for indice_dia, dia in enumerate(dias):

        funciones = []

        for i in range(5):

            funcion = {
                "pelicula": peliculas[i],
                "sala": salas[(i + indice_dia) % 5],
                "horario": horarios[(i + indice_dia) % 5],
                "formato": formatos[(i + indice_dia) % 4],
                "precio": precios[formatos[(i + indice_dia) % 4]],
                "asientos": crear_matriz()
            }

            funciones.append(funcion)

        cartelera[dia] = funciones

    return cartelera


# ------------------------------------------------------------
# 4. FUNCION PARA LEER NUMEROS ENTEROS
# ------------------------------------------------------------

def leer_entero(mensaje, minimo, maximo):

    while True:

        try:
            numero = int(input(mensaje))

            if minimo <= numero <= maximo:
                return numero
            else:
                print("Error: seleccione un numero entre",
                      minimo, "y", maximo)

        except ValueError:
            print("Error: debe introducir un numero entero.")


# ------------------------------------------------------------
# 5. MOSTRAR CARTELERA
# ------------------------------------------------------------

def mostrar_cartelera(funciones, dia):
    # funcion muestra la cartelera de un dia especifico
    print("\n======================================")
    print("         CARTELERA CINEMAX")
    print("              ", dia)
    print("======================================")

    for i, funcion in enumerate(funciones):

        print(f"\nFuncion {i + 1}")
        print("Pelicula:", funcion["pelicula"])
        print("Sala:", funcion["sala"])
        print("Horario:", funcion["horario"])
        print("Formato:", funcion["formato"])
        print("Precio: RD$", funcion["precio"])

    print("\n======================================")


# ------------------------------------------------------------
# 6. SELECCIONAR UNA FUNCION
# ------------------------------------------------------------

def seleccionar_funcion(funciones):

    print("\nSeleccione una funcion:")

    for i, funcion in enumerate(funciones):

        print(
            f"{i + 1}. {funcion['pelicula']} - "
            f"{funcion['sala']} - {funcion['horario']}"
        )

    seleccion = leer_entero(
        "Ingrese el numero de funcion: ", 1, len(funciones)
    )

    return funciones[seleccion - 1]


# ------------------------------------------------------------
# 7. MOSTRAR ASIENTOS
# ------------------------------------------------------------

def mostrar_asientos(matriz):

    print("\n              PANTALLA")
    print("---------------------------------")
    print("       1  2  3  4  5  6")

    for i, fila in enumerate(matriz):

        print(f"Fila {i + 1} ", end="")

        for asiento in fila:
            print(f" {asiento} ", end="")

        print()

    print("---------------------------------")
    print(". = Disponible | X = Ocupado")


# ------------------------------------------------------------
# 8. CONTAR ASIENTOS
# ------------------------------------------------------------

def contar_asientos(matriz, estado):

    if estado not in [".", "X"]:
        print("Estado de asiento no valido.")
        return 0

    contador = 0

    for fila in matriz:

        for asiento in fila:

            if asiento == estado:
                contador += 1

    return contador


# ------------------------------------------------------------
# 9. CONSULTAR DISPONIBILIDAD
# ------------------------------------------------------------

def consultar_disponibilidad(matriz):

    libres = contar_asientos(matriz, ".")
    ocupados = contar_asientos(matriz, "X")

    total = len(matriz) * len(matriz[0])

    porcentaje_ocupacion = ocupados / total * 100
    porcentaje_disponibilidad = libres / total * 100

    print("\n======= DISPONIBILIDAD =======")
    print("Total de asientos:", total)
    print("Asientos libres:", libres)
    print("Asientos ocupados:", ocupados)

    print(f"Porcentaje de ocupacion: {porcentaje_ocupacion:.2f}%")
    print(f"Porcentaje de disponibilidad: {porcentaje_disponibilidad:.2f}%")

    print("==============================")


# ------------------------------------------------------------
# 10. RESERVAR ASIENTO
# ------------------------------------------------------------

def reservar_asiento(matriz):

    mostrar_asientos(matriz)

    fila = leer_entero(
        "Ingrese el numero de fila (1-5): ", 1, 5
    ) - 1

    columna = leer_entero(
        "Ingrese el numero de columna (1-6): ", 1, 6
    ) - 1

    if matriz[fila][columna] == "X":

        print("Error: el asiento ya esta ocupado.")

    else:

        matriz[fila][columna] = "X"

        print("Reserva realizada correctamente.")

    mostrar_asientos(matriz)


# ------------------------------------------------------------
# 11. CANCELAR RESERVA
# ------------------------------------------------------------

def cancelar_reserva(matriz):

    mostrar_asientos(matriz)

    fila = leer_entero(
        "Ingrese el numero de fila (1-5): ", 1, 5
    ) - 1

    columna = leer_entero(
        "Ingrese el numero de columna (1-6): ", 1, 6
    ) - 1

    if matriz[fila][columna] == ".":

        print("Error: el asiento ya esta libre.")

    else:

        matriz[fila][columna] = "."

        print("Reserva cancelada correctamente.")

    mostrar_asientos(matriz)


# ------------------------------------------------------------
# 12. SELECCIONAR DIA
# ------------------------------------------------------------

def seleccionar_dia():

    print("\n======= DIAS DISPONIBLES =======")

    for i, dia in enumerate(dias):
        print(f"{i + 1}. {dia}")

    seleccion = leer_entero(
        "Seleccione el dia: ", 1, 7
    )

    return dias[seleccion - 1]


# ------------------------------------------------------------
# 13. MENU PRINCIPAL
# ------------------------------------------------------------

def menu_principal(cartelera):

    dia_elegido = seleccionar_dia()

    opcion = -1

    while opcion != 0:

        print("\n======================================")
        print("             CINEMAX")
        print("       Sistema de Reservas")
        print("======================================")
        print("Dia seleccionado:", dia_elegido)
        print("--------------------------------------")

        print("1. Mostrar cartelera")
        print("2. Mostrar asientos")
        print("3. Reservar asiento")
        print("4. Consultar disponibilidad")
        print("5. Cancelar reserva")
        print("6. Cambiar dia")
        print("0. Salir")

        print("--------------------------------------")

        opcion = leer_entero(
            "Seleccione una opcion: ", 0, 6
        )

        if opcion == 0:

            print("\nGracias por utilizar CineMax.")

        elif opcion == 1:

            mostrar_cartelera(
                cartelera[dia_elegido], dia_elegido
            )

        elif opcion == 2:

            funcion = seleccionar_funcion(
                cartelera[dia_elegido]
            )

            mostrar_asientos(funcion["asientos"])

        elif opcion == 3:

            funcion = seleccionar_funcion(
                cartelera[dia_elegido]
            )

            reservar_asiento(funcion["asientos"])

        elif opcion == 4:

            funcion = seleccionar_funcion(
                cartelera[dia_elegido]
            )

            consultar_disponibilidad(
                funcion["asientos"]
            )

        elif opcion == 5:

            funcion = seleccionar_funcion(
                cartelera[dia_elegido]
            )

            cancelar_reserva(funcion["asientos"])

        elif opcion == 6:

            dia_elegido = seleccionar_dia()


# ------------------------------------------------------------
# 14. EJECUCION DEL PROGRAMA
# ------------------------------------------------------------

def main():

    print("======================================")
    print("       BIENVENIDO A CINEMAX")
    print("======================================")

    cartelera = crear_cartelera()

    menu_principal(cartelera)


# INICIAR PROGRAMA

if __name__ == "__main__":
    main()
