from red import router, dispositivo
from red import asignar_conexiones, estado_red

# VALIDACION DE DATOS
def pedir_nombre(mensaje, objetos):
    while True:
        nombre = input(mensaje).strip()
        if nombre == "":
            print("El nombre no puede estar vacio.")
            continue
        repetido = False
        for objeto in objetos:
            if objeto.nombre.lower() == nombre.lower():
                repetido = True
                break
        if repetido:
            print("Este nombre ya existe.")
            continue
        return nombre

def pedir_capacidad():
    while True:
        try:
            capacidad = int(input("Capacidad maxima: "))
        except ValueError:
            print("Debes introducir un numero entero.")
            continue
        if capacidad <= 0:
            print("La capacidad debe ser mayor que cero.")
            continue
        return capacidad

def pedir_signal(nombre_router):
    while True:
        signal = input(
            f"Señal de {nombre_router} (dBm): "
        ).strip()
        if signal == "":
            return None
        try:
            return int(signal)
        except ValueError:
            print("Introduce un numero entero o deja el campo vacio.")

# AÑADIR ROUTER
def anadir_router(routers):
    nombre = pedir_nombre("Nombre del router: ", routers)
    capacidad = pedir_capacidad()
    nuevo_router = router(nombre, capacidad)
    routers.append(nuevo_router)
    print("Router añadido correctamente.")


# AÑADIR DISPOSITIVO
def anadir_dispositivo(routers, dispositivos):
    if len(routers) == 0:
        print("Primero debes añadir un router.")
        return
    nombre = pedir_nombre("Nombre del dispositivo: ", dispositivos)
    signals = {}
    for router_actual in routers:
        signal = pedir_signal(router_actual.nombre)
        if signal is not None:
            signals[router_actual.nombre] = signal
    nuevo_dispositivo = dispositivo(nombre, signals)
    dispositivos.append(nuevo_dispositivo)
    print("Dispositivo añadido correctamente.")

# MOSTRAR ESTADO DE LA RED
def mostrar_estado(routers, dispositivos):
    estado = estado_red(routers, dispositivos)
    print("\n====== ESTADO DE LA RED ======")
    for informacion in estado["routers"]:
        print("\n------------------------------")
        print("Router:", informacion["nombre"])
        if informacion["activo"]:
            print("Estado: Activo")
        else:
            print("Estado: Averiado")

        print("Capacidad:", informacion["capacidad"])
        print("Conectados:", informacion["cantidad"])
        print("Ocupacion:", informacion["ocupacion"], "%")
        print("Dispositivos:", informacion["conectados"])
    print("\nDispositivos sin conexion:")

    for nombre in estado["sin_conexion"]:
        print(nombre)
    if len(estado["sin_conexion"]) == 0:
        print("Ninguno")

# MENU PRINCIPAL
def main():
    routers = []
    dispositivos = []
    while True:
        print("\n========== WiFlow ==========")
        print("1. Añadir router")
        print("2. Añadir dispositivo")
        print("3. Asignar conexiones")
        print("4. Mostrar estado de la red")
        print("0. Salir")

        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "1":
            anadir_router(routers)
        elif opcion == "2":
            anadir_dispositivo(routers, dispositivos)
        elif opcion == "3":
            asignar_conexiones(routers, dispositivos)
            print("Asignacion de conexiones finalizada.")
        elif opcion == "4":
            mostrar_estado(routers, dispositivos)
        elif opcion == "0":
            print("Saliendo de WiFlow...")
            break
        else:
            print("Opcion incorrecta.")

# EJECUTAR PROGRAMA
if __name__ == "__main__":
    main()