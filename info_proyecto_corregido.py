"""
Tienda Aurelion - Visor de Documentación (Versión Corregida)
Mejoras: validación robusta, ayuda (h), salida rápida (q), formato consistente.
Solo funciones; sin clases ni librerías externas.
"""

SEPARADOR = "-" * 70
TITULO = "Tienda Aurelion - Visor de Documentación"

TEMA_PROBLEMA = """
## 1. Tema, problema y solución
Tema: Gestión operativa de una tienda minorista.
Problema: Acceso rápido a la documentación del proyecto desde terminal.
Solución: Un programa en consola que muestra las secciones clave de forma interactiva.
"""

DATASET = """
## 2. Dataset de referencia
Archivos: productos.xlsx, clientes.xlsx, ventas.xlsx, detalle_ventas.xlsx.
Estructura: catálogo, clientes, ventas y detalle de ítems vendidos.
"""

INFO = """
## 3. Información del programa
Menú con 4 secciones, validación de opción, ayuda (h) y salida (q).
Flujo: menú -> seleccionar -> mostrar -> volver.
"""

SUGERENCIAS = """
## 4. Sugerencias IA (aceptadas)
- Constantes para textos; código más legible.
- Validación con control de rango y mensajes precisos.
- Encabezados y separadores consistentes por pantalla.
"""

AYUDA = """
Ayuda rápida:
  - Ingrese 1..4 para ver una sección.
  - Ingrese 0 o 'q' para salir.
  - Ingrese 'h' para ver esta ayuda.
"""

def limpiar_pantalla():
    print("\033[2J\033[H", end="")  # Secuencia ANSI: limpiar y mover cursor al inicio

def encabezado():
    print(TITULO)
    print(SEPARADOR)

def menu():
    print("1) Tema, problema y solución")
    print("2) Dataset de referencia")
    print("3) Información del programa")
    print("4) Sugerencias y mejoras")
    print("h) Ayuda")
    print("0 / q) Salir")
    print(SEPARADOR)

def mostrar(texto):
    print(texto.strip())
    print(SEPARADOR)

def leer_opcion():
    entrada = input("Seleccione una opción: ").strip().lower()
    if entrada in {"q"}:
        return "salir"
    if entrada in {"h"}:
        return "ayuda"
    try:
        valor = int(entrada)
        return valor
    except ValueError:
        return "invalida"

def despachar(op):
    if op == 1:
        mostrar(TEMA_PROBLEMA)
    elif op == 2:
        mostrar(DATASET)
    elif op == 3:
        mostrar(INFO)
    elif op == 4:
        mostrar(SUGERENCIAS)
    else:
        print("Error: opción fuera de rango. Elija 0, 1, 2, 3, 4, 'h' o 'q'.")

def pausar():
    input("\nPresione Enter para volver al menú...")

def main():
    while True:
        limpiar_pantalla()
        encabezado()
        menu()
        opcion = leer_opcion()
        if opcion == "salir" or opcion == 0:
            print("Gracias por usar el visor. Fin.")
            break
        elif opcion == "ayuda":
            mostrar(AYUDA)
            pausar()
        elif isinstance(opcion, int) and 1 <= opcion <= 4:
            despachar(opcion)
            pausar()
        elif opcion == "invalida":
            print("Entrada inválida: escriba 0-4, 'h' o 'q'.")
            pausar()
        else:
            print("Error: opción no reconocida.")
            pausar()

if __name__ == "__main__":
    main()