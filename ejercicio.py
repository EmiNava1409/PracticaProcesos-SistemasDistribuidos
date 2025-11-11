import multiprocessing
import threading
import time
import os

def procesar_imagen_pool(nombre_imagen):
    #PIDs diferentes
    print(f"Procesando {nombre_imagen} en proceso {os.getpid()}")
    time.sleep(len(nombre_imagen) * 0.2)  
    tamaño_resultante = len(nombre_imagen) * 100
    return (nombre_imagen, tamaño_resultante)

def procesar_imagen_thread(nombre_imagen):
    #PIDs diferentes
    print(f"Procesando {nombre_imagen} en hilo {threading.get_ident()}")
    time.sleep(len(nombre_imagen) * 0.2)
    tamaño_resultante = len(nombre_imagen) * 100
    return (nombre_imagen, tamaño_resultante)

def procesar_imagen_progress(nombre_imagen, contador):
    #PIDs diferentes
    print(f"Procesando {nombre_imagen} en proceso {os.getpid()}")
    time.sleep(len(nombre_imagen) * 0.2)
    with contador.get_lock():  
        contador.value += 1
        print(f"Progreso: {contador.value} imágenes procesadas")

def main():
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    print("==Procesamiento con multiprocessing.Pool ==")
    inicio = time.time()

    #usar multiprocessing.Pool 
    with multiprocessing.Pool(processes=4) as pool:  
        resultados_pool = pool.map(procesar_imagen_pool, imagenes)

    tiempo_total = time.time() - inicio
    print(f"Tiempo total Pool: {tiempo_total:.2f} segundos")
    for nombre, tamaño in resultados_pool:
        print(f"{nombre}: {tamaño}KB")

    print("\n===Procesamiento con hilos (threading) ===")
    resultados_thread = [None] * len(imagenes)
    hilos = []

    def worker(i, nombre):  
        resultados_thread[i] = procesar_imagen_thread(nombre)

    inicio = time.time()
    for i, nombre in enumerate(imagenes):
        hilo = threading.Thread(target=worker, args=(i, nombre))  
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()
    tiempo_total = time.time() - inicio
    print(f"Tiempo total Hilos: {tiempo_total:.2f} segundos")
    for nombre, tamaño in resultados_thread:
        print(f"{nombre}: {tamaño}KB")

    print("\n===Procesamiento con barra de progreso compartida ===")
    contador = multiprocessing.Value('i', 0)  
    procesos = []

    inicio = time.time()
    for nombre in imagenes:
        p = multiprocessing.Process(target=procesar_imagen_progress, args=(nombre, contador))  
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()
    tiempo_total = time.time() - inicio
    print(f"Todas las imágenes procesadas en {tiempo_total:.2f} segundos")
    print(f"Progreso final: {contador.value} imágenes procesadas")


if __name__ == '__main__':
    main()
