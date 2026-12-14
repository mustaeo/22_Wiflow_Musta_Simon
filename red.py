class router:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad
        self.activo = True

class dispositivo:
    def __init__(self, nombre, signals):
        self.nombre = nombre
        self.signals = signals.copy()
        self.router = None

def contar_conectados(router, dispositivos):
    contador = 0
    for dispositivo in dispositivos:
        if dispositivo.router == router.nombre:
            contador += 1
    return contador

def buscar_mejor_router(dispositivo, routers, dispositivos):
    mejor_router = None
    mejor_signal = None
    for router in routers:
        if router.activo == False:
            continue
        if contar_conectados(router, dispositivos) >= router.capacidad:
            continue
        if router.nombre not in dispositivo.signals:
            continue
        signal = dispositivo.signals[router.nombre]
        if mejor_signal is None or signal > mejor_signal:
            mejor_signal = signal
            mejor_router = router.nombre
    return mejor_router

def asignar_conexiones(routers, dispositivos):
    for dispositivo in dispositivos:
        if dispositivo.router == None:
            dispositivo.router = buscar_mejor_router(dispositivo, routers, dispositivos)


# PRUEBAS

if __name__ == "__main__":
    # Crear routers
    router1 = router("AP1", 1)
    router2 = router("AP2", 2)
    # Crear dispositivos
    dispositivo1 = dispositivo("Movil1", {"AP1": -40, "AP2": -65})
    dispositivo2 = dispositivo("Movil2", {"AP1": -50, "AP2": -35})
    dispositivo3 = dispositivo("Portatil1", {"AP1": -60})
    # Crear listas
    routers = [router1, router2]
    dispositivos = [dispositivo1, dispositivo2, dispositivo3]
    # Ejecutar el algoritmo
    asignar_conexiones(routers, dispositivos)
    # Mostrar resultados
    for dispositivo in dispositivos:
        print(dispositivo.nombre, dispositivo.router)