# 22_Wiflow_Musta_Simon
En este archivo readme habra constancia de todos los pasos a seguir, cuales se han completado, los problemas e incidencias con las que nos hemos encontrado, en que momentos hemos utilizado IA, y mas, con tal de ayudarnos para mas tarde hacer la memoria.

Abajo del todo del archivo indicaremos paso a paso como ejecutar nuestro pequeño programa.

# FUNCIONAMIENTO WIFLOW
La idea es que funcione de la siguiente manera:
    1. Se crea una red wifi (routers, dispositivos...)
    2. Se ejecuta el algoritmo de conexion (se busca el mejor router para cada dispositivo)
    3. Visualizar red (quien esta conectado con quien, etc...)
    4. Poder simular una averia (desconectar y reasignar dispositivos)
    5. Guardar y recuperar la simulacion con JSON

# ESTRUCTURA DE ARCHIVOS
He utilizado algo de IA para poder guiarme de cuantos archivos necesitaremos para completar nuestro proyecto:
    - Main.py (Menu principal e interacciones con el usuario)
    - red.py (Clases y lógica de simulación de la red.)
    - archivos.py (Guardar y cargar configuraciones JSON.)
    - test_red.py (Pruebas del funcionamiento del programa.)
    - red.json (Datos guardados y ejemplo de simulación.)
    - README.md (Descripción e instrucciones de ejecución.)

# PASOS DE DESARROLLO

## L3 - VERSIÓN BETA
(Usos de IA:
    - Ayuda para algunos errores simples de codigo
    - Organizar los pasos entre yo y mi compañero
    - Organizar el desarrollo para poder separar las entregas entre la beta y la definitiva)
    
Empezamos creando las clases Router y Dispositivo para poder representar los diferentes elementos de nuestra red. De esta manera, cada objeto tendrá sus propios atributos y podremos trabajar con diferentes routers y dispositivos de forma organizada.

1. CREAR LAS CLASES (red.py)
    - [x] Crear la clase Router (nombre, capacidad y estado).
    - [x] Crear la clase Dispositivo (nombre, señales y router asociado).
    - [x] Inicializar los atributos mediante __init__ y self.
    - [x] Crear objetos de ejemplo para comprobar las clases.

Creamos las funciones necesarias para conectar automáticamente cada dispositivo al router disponible con mejor intensidad de señal. Para ello, tendremos en cuenta la capacidad, el estado y la cobertura de cada router. Esta será la lógica principal de nuestro programa.

2. PROGRAMAR EL ALGORITMO DE CONEXIÓN (red.py)
    - [x] Crear una función para contar los dispositivos conectados a un router.
    - [x] Crear una función para buscar el mejor router disponible.
    - [x] Descartar los routers averiados, llenos o sin cobertura.
    - [x] Comparar las intensidades de señal de los routers disponibles.
    - [x] Crear una función para asignar las conexiones a los dispositivos.
    - [x] Comprobar que el algoritmo funciona correctamente.

Creamos una función que nos permite obtener información sobre el estado de la red, los dispositivos conectados a cada router, su porcentaje de ocupación y los dispositivos sin conexión. Devolvemos esta información mediante diccionarios y listas para poder utilizarla posteriormente en diferentes interfaces.

3. ESTADO DE LA RED (red.py)
    - [x] Crear una función para obtener el estado de cada router.
    - [x] Obtener los dispositivos conectados a cada router.
    - [x] Calcular el porcentaje de ocupación de cada router.
    - [x] Identificar los dispositivos sin conexión.

Creamos un menú principal para que el usuario pueda interactuar con el programa desde la terminal. Desde este archivo utilizamos las clases y funciones de red.py, separando así la lógica del programa de la interacción con el usuario.

4. CREAR EL MENÚ PRINCIPAL BÁSICO (main.py)
    - [x] Importar las clases y funciones de red.py.
    - [x] Crear las listas de routers y dispositivos.
    - [x] Crear el menú mediante un bucle while.
    - [x] Programar la opción de añadir routers.
    - [x] Programar la opción de añadir dispositivos y sus señales.
    - [x] Incorporar la opción de asignar conexiones.
    - [x] Incorporar la opción de mostrar el estado de la red.
    - [x] Programar la opción de salir del programa.

Añadimos diferentes comprobaciones para evitar que el usuario introduzca datos incorrectos que puedan provocar errores en el programa. Para ello, utilizamos funciones auxiliares, condicionales, bucles y try-except, permitiendo al usuario corregir los datos sin que el programa se cierre.

5. VALIDACIÓN BÁSICA DE DATOS (main.py)
    - [x] Comprobar que no existan nombres repetidos o vacíos.
    - [x] Comprobar que las capacidades sean enteros positivos.
    - [x] Comprobar que las señales introducidas sean válidas.
    - [x] Controlar las opciones incorrectas del menú.

## ENTREGA FINAL - DESARROLLO COMPLETO
6. SIMULACIÓN DE AVERÍAS (red.py)
    - [ ] Crear una función para desactivar un router.
    - [ ] Identificar los dispositivos conectados al router averiado.
    - [ ] Desconectar los dispositivos afectados.
    - [ ] Reutilizar el algoritmo de conexión para intentar reconectarlos.
    - [ ] Comprobar que los demás dispositivos mantienen su conexión.
    - [ ] Incorporar la opción de simular averías al menú principal.

7. GUARDAR Y CARGAR LA RED (archivos.py)
    - [ ] Importar la biblioteca json.
    - [ ] Convertir los objetos en diccionarios.
    - [ ] Crear una función para guardar la red mediante json.dump().
    - [ ] Crear una función para recuperar la red mediante json.load().
    - [ ] Reconstruir los objetos a partir de los datos recuperados.
    - [ ] Controlar posibles errores de lectura y escritura.
    - [ ] Conservar la red anterior si se produce un error al cargar.
    - [ ] Incorporar las opciones de guardar y cargar al menú principal.
    - [ ] Crear un archivo JSON con una configuración de ejemplo.

8. MEJORAR LA VALIDACIÓN DE DATOS
    - [ ] Revisar las validaciones implementadas en la beta.
    - [ ] Controlar posibles errores durante la simulación de averías.
    - [ ] Validar los datos recuperados de los archivos JSON.
    - [ ] Mejorar los mensajes de error del programa.
    - [ ] Comprobar situaciones no contempladas anteriormente.

9. REALIZAR PRUEBAS COMPLETAS (test_red.py)
    - [ ] Repetir las pruebas realizadas en la versión beta.
    - [ ] Comprobar la reconexión de dispositivos ante averías.
    - [ ] Comprobar averías sin posibilidad de reconexión.
    - [ ] Comprobar que se guardan y recuperan correctamente los datos.
    - [ ] Comprobar la gestión de archivos incorrectos.
    - [ ] Corregir los errores encontrados.

10. MEJORAR LA INTERFAZ DEL PROGRAMA (OPCIONAL)
    - [ ] Investigar bibliotecas para crear interfaces gráficas.
    - [ ] Valorar el uso de Streamlit.
    - [ ] Crear un archivo app.py para la interfaz.
    - [ ] Reutilizar las clases y funciones ya desarrolladas.
    - [ ] Sustituir el menú de terminal por botones y formularios.
    - [ ] Representar visualmente los routers y sus dispositivos.
    - [ ] Incorporar indicadores de ocupación y estado de la red.
    - [ ] Incorporar las funciones de simulación de averías.
    - [ ] Incorporar las funciones de guardar y cargar la red.
    - [ ] Comprobar el funcionamiento de la interfaz.
    - [ ] Añadir las dependencias en requirements.txt.

