# 22_Wiflow_Musta_Simon
En este archivo readme habra constancia de todos los pasos a seguir, cuales se han completado los problemas e incidencias con las que nos hemos encontrado, en que momentos hemos utilizado IA, y mas, con tal de ayudarnos para mas tarde hacer la memoria.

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

# PASOS DE DESARROLLO (M = Musta, S = Simon)
1. (M) CREAR LAS CLASES (red.py)
    - [X] Crear la clase Router (nombre, capacidad y estado).
    - [X] Crear la clase Dispositivo (nombre, señales y router asociado).
    - [X] Inicializar los atributos mediante __init__ y self.
    - [X] Crear objetos de ejemplo para comprobar las clases.

        (Se ha utilizado IA para hacer las pruebas de objetos mas rapidamente. Se ha eliminado debido a que son pruebas para comprobar la funcionalidad del codigo)
    
2. (M) PROGRAMAR EL ALGORITMO DE CONEXIÓN (red.py)
    - [X] Crear una función para contar los dispositivos conectados a un router.
    - [X] Crear una función para buscar el mejor router disponible.
    - [X] Descartar los routers averiados, llenos o sin cobertura.
    - [X] Comparar las intensidades de señal de los routers disponibles.
    - [X] Crear una función para asignar las conexiones a los dispositivos.
    - [X] Comprobar que el algoritmo funciona correctamente.

3. ESTADO DE LA RED (red.py)
    - [ ] Crear una función para obtener el estado de cada router.
    - [ ] Obtener los dispositivos conectados a cada router.
    - [ ] Calcular el porcentaje de ocupación de cada router.
    - [ ] Identificar los dispositivos sin conexión.

4. SIMULACIÓN DE AVERÍAS (red.py)
    - [ ] Crear una función para desactivar un router.
    - [ ] Identificar los dispositivos conectados al router averiado.
    - [ ] Desconectar los dispositivos afectados.
    - [ ] Reutilizar el algoritmo de conexión para intentar reconectarlos.
    - [ ] Comprobar que los demás dispositivos mantienen su conexión.

5. CREAR EL MENÚ PRINCIPAL (main.py)
    - [ ] Importar las clases y funciones de red.py.
    - [ ] Crear las listas de routers y dispositivos.
    - [ ] Crear el menú mediante un bucle while.
    - [ ] Programar la opción de añadir routers.
    - [ ] Programar la opción de añadir dispositivos y sus señales.
    - [ ] Incorporar la opción de asignar conexiones.
    - [ ] Incorporar la opción de mostrar el estado de la red.
    - [ ] Incorporar la opción de simular averías.
    - [ ] Programar la opción de salir del programa.

6. VALIDACIÓN DE DATOS (main.py)
    - [ ] Comprobar que no existan nombres repetidos o vacíos.
    - [ ] Comprobar que las capacidades sean enteros positivos.
    - [ ] Comprobar que las intensidades de señal sean válidas.
    - [ ] Controlar las opciones incorrectas del menú.
    - [ ] Gestionar los errores mediante condicionales y try-except.

7. GUARDAR Y CARGAR LA RED (archivos.py)
    - [ ] Importar la biblioteca json.
    - [ ] Convertir los objetos en diccionarios.
    - [ ] Crear una función para guardar la red mediante json.dump().
    - [ ] Crear una función para recuperar la red mediante json.load().
    - [ ] Reconstruir los objetos a partir de los datos recuperados.
    - [ ] Controlar posibles errores de lectura y escritura.
    - [ ] Conservar la red anterior si se produce un error al cargar.
    - [ ] Incorporar las opciones de guardar y cargar al menú principal.

8. REALIZAR PRUEBAS (test_red.py)
    - [ ] Comprobar la asignación al router con mejor señal.
    - [ ] Comprobar situaciones con routers saturados.
    - [ ] Comprobar situaciones sin cobertura.
    - [ ] Comprobar situaciones con señales iguales.
    - [ ] Comprobar la reconexión de dispositivos ante averías.
    - [ ] Comprobar la validación de entradas incorrectas.
    - [ ] Comprobar que se guardan y recuperan correctamente los datos.
    - [ ] Corregir los errores encontrados.

9. PREPARAR LA ENTREGA L3
    - [ ] Comprobar que la versión beta sea ejecutable.
    - [ ] Actualizar el README con las instrucciones de ejecución.
    - [ ] Documentar las pruebas realizadas.
    - [ ] Explicar las dificultades encontradas y el trabajo pendiente.
    - [ ] Subir la versión beta a GitHub.
    - [ ] Entregar el enlace al repositorio.

10. MEJORAR LA INTERFAZ DEL PROGRAMA (OPCIONAL)
    - [ ] Investigar bibliotecas para crear interfaces gráficas.
    - [ ] Valorar el uso de Streamlit.
    - [ ] Crear un archivo app.py para la interfaz.
    - [ ] Reutilizar las clases y funciones ya desarrolladas.
    - [ ] Sustituir el menú de terminal por botones y formularios.
    - [ ] Representar visualmente los routers y sus dispositivos.
    - [ ] Incorporar indicadores de ocupación y estado de la red.
    - [ ] Comprobar el funcionamiento de la interfaz.
    - [ ] Añadir las dependencias en requirements.txt.

11. PREPARAR LA ENTREGA FINAL
    - [ ] Realizar las últimas pruebas del programa.
    - [ ] Corregir y mejorar la organización del código.
    - [ ] Añadir configuraciones de ejemplo.
    - [ ] Actualizar el README.
    - [ ] Preparar la memoria final en PDF.
    - [ ] Grabar el vídeo de demostración.
    - [ ] Subir e identificar la versión definitiva en GitHub.
    - [ ] Realizar la entrega final.
