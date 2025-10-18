"""
Tienda Aurelion - Visor de Documentación (Versión Original)
Requisitos: solo funciones, sin clases ni librerías externas.
"""

SEPARADOR = "-" * 60

TEMA_PROBLEMA = """
## 1. Tema, problema y solución
Tema: Gestión operativa de una tienda minorista.
Problema: Acceso rápido a la documentación del proyecto desde terminal.
Solución: Un programa en consola que muestra las secciones clave.
"""

DATASET = """
## 2. Dataset de referencia
Archivos Excel: productos, clientes, ventas, detalle_ventas.
Contienen catálogo, clientes, ventas y el detalle de ítems.
"""

INFO = """
## 3. Información del programa
Navegación por menú: opciones 1-4 muestran secciones; 0 sale.
Incluye validación básica y retorno al menú.
"""

SUGERENCIAS = """
## 4. Sugerencias IA (resumen)
- Separar textos en constantes.
- Validar entradas del usuario.
- Mejorar formato visual del menú.
"""

def imprimir_encabezado():
    print("\nTienda Aurelion - Visor de Documentación")
    print(SEPARADOR)

def imprimir_menu():
    print("1) Tema, problema y solución")
    print("2) Dataset de referencia")
    print("3) Información del programa")
    print("4) Sugerencias y mejoras")
    print("0) Salir")
    print(SEPARADOR)

def imprimir_seccion(opcion):
    if opcion == 1:
        print(TEMA_PROBLEMA)
    elif opcion == 2:
        print(DATASET)
    elif opcion == 3:
        print(INFO)
    elif opcion == 4:
        print(SUGERENCIAS)
    else:
        print("Opción inválida.")

def pedir_opcion():
    try:
        return int(input("Seleccione una opción: "))
    except ValueError:
        return -1

def main():
    while True:
        imprimir_encabezado()
        imprimir_menu()
        op = pedir_opcion()
        if op == 0:
            print("Gracias por usar el visor. Fin.")
            break
        elif 1 <= op <= 4:
            imprimir_seccion(op)
            input("\nPresione Enter para continuar...")
        else:
            print("Error: ingrese un número válido (0-4).")

if __name__ == "__main__":
    main()