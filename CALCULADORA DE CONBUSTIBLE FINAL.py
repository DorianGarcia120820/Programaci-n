
# CALCULADORA DE CONSUMO DE COMBUSTIBLE
# Almacenamiento de analisis mediante tuplas

# Lista para guardar todos los analisis
historial = []

while True:

    print("\n======================================")
    print(" CALCULADORA DE CONSUMO DE COMBUSTIBLE")
    print("======================================")
    print("1. Realizar nuevo analisis")
    print("2. Consultar historial")
    print("3. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":

        # Entrada de datos
        distancia = float(input("Ingrese la distancia recorrida (km): "))
        litros = float(input("Ingrese los litros utilizados: "))
        precio = float(input("Ingrese el precio por litro: $"))

        # Validacion
        if distancia > 0 and litros > 0 and precio >= 0:

            # Calculos
            rendimiento = distancia / litros
            costo = litros * precio

            # Guardar los datos en una tupla
            analisis = (distancia, litros, precio, rendimiento, costo)

            # Agregar la tupla al historial
            historial.append(analisis)

            print("\nANALISIS GUARDADO CORRECTAMENTE")
            print("Rendimiento:", round(rendimiento, 2), "km/L")
            print("Costo total: $", round(costo, 2))

        else:
            print("\nERROR: Los datos ingresados son incorrectos.")

    elif opcion == "2":

        # Consultar los analisis guardados
        if len(historial) > 0:

            print("\n========== HISTORIAL DE ANALISIS ==========")

            for i, analisis in enumerate(historial, start=1):

                print("\nAnalisis numero:", i)
                print("Distancia:", analisis[0], "km")
                print("Litros utilizados:", analisis[1])
                print("Precio por litro: $", analisis[2])
                print("Rendimiento:", round(analisis[3], 2), "km/L")
                print("Costo total: $", round(analisis[4], 2))

        else:
            print("\nNo existen analisis guardados.")

    elif opcion == "3":

        print("\nGracias por utilizar el programa.")
        break

    else:
        print("\nOpcion incorrecta. Intente nuevamente.")
