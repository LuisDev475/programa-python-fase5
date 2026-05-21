#Importar el modulo random para generar datos aleatorios
import random

#Funcion para generar sesiones de clientes con duración y número de clics aleatorios
def generar_sesiones():
    numero_clientes = random.randint(5, 10)
    sesiones = []
    for i in range(numero_clientes):
        id_cliente = f"C{i+1}"
        duracion = random.randint(1, 5)
        clics = random.randint(1, 10)
        sesiones.append((id_cliente, duracion, clics))
    return sesiones

#Funcion para clasificar el compromiso
def clasificar_compromiso(duracion, clics):
    if duracion >= 180 and clics > 8:
        return "Alto"
    elif duracion < 60 and clics <  3:
        return "Bajo"
    else:
        return "Medio"

matriz = generar_sesiones()


print("Informe de compromiso:\n")
for sesion in matriz:
    id_cliente, duracion, clics = sesion
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"Cliente: {id_cliente} | Duración: {duracion}s | Clics: {clics} | {clasificacion}")
