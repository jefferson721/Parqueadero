#lista vacia
parqueadero = []
# Capacidad
capacidad_carros = 5
capacidad_motos = 3

# menu
def mostrar_menu():
    print("\n--- Parqueadero ---")
    print("1. Ingreso vehículo")
    print("2. Salida vehículo")
    print("3. listado vehículos en el parqueadero")
    print("4. Salida"
          "")
# funcion crea diccionario placa/tipo
def ingreso_vehiculo():
    if len([v for v in parqueadero if v["tipo"] == "carro"]) >= capacidad_carros:
        print("No hay cupo para carros.")
        return
    if len([v for v in parqueadero if v["tipo"] == "moto"]) >= capacidad_motos:
        print("No hay cupo para motos.")
        return
    placa = input("Ingrese la placa del vehiculo entrante: ")
    tipo = input("Tipo de vehículo (carro/moto): ").lower()
    if tipo not in ("carro", "moto"):
        print("Ingrese un tipo válido.")
        return
    vehiculo = {"placa": placa, "tipo": tipo}
    parqueadero.append(vehiculo)
    print("Vehículo ingreso correctamente.")

def retiro_vehiculo():
    placa = input("Ingrese la placa del vehículo saliente: ")
    for i, vehiculo in enumerate(parqueadero):
        if vehiculo["placa"] == placa:
            parqueadero.pop(i)
            print("Vehículo salio correctamente.")
            return
    print("Vehículo no encontrado.")

def listar_vehiculos():
    if not parqueadero:
        print("No hay vehículos en el parqueadero.")
        return
    print("\nVehículos en el parqueadero:")
    for v in parqueadero:
        print(f"Placa: {v['placa']}, Tipo: {v['tipo']}")

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        ingreso_vehiculo()
    elif opcion == "2":
        retiro_vehiculo()
    elif opcion == "3":
        listar_vehiculos()
    elif opcion == "4":
        print("Saliendo del sistema.")
        break
    else:
        print("Opción no válida.")