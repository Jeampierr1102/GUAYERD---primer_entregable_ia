# Proyecto: Tienda Aurelion

## 1. Tema, problema y solución
**Tema.** Gestión operativa de una tienda minorista basada en registros de productos, clientes y ventas.  
**Problema.** El equipo necesita una forma rápida, clara y reproducible de **consultar la documentación del proyecto** desde la terminal, sin depender de software externo ni lectura directa de archivos.  
**Solución.** Un **programa en Python (CLI)** que presenta la documentación de forma interactiva y validada. La primera versión se enfoca en navegación básica; la versión corregida refina la experiencia con validaciones, atajos y formato legible en consola.

## 2. Dataset de referencia: fuente, definición, estructura, tipos y escala
**Fuente.** Archivos proporcionados por el curso en formato Excel (`.xlsx`).  
**Definición.** Conjunto de tablas que modelan un flujo de ventas: catálogo de productos, clientes, ventas y el detalle de ítems vendidos.  

### productos.xlsx — 100 filas x 4 columnas

| Campo | Tipo | Escala |
|---|---|---|
| `id_producto` | int | Nominal |
| `nombre_producto` | str | Nominal |
| `categoria` | str | Nominal |
| `precio_unitario` | int | Razón |


Muestra (3 filas):

|   id_producto | nombre_producto   | categoria   |   precio_unitario |
|--------------:|:------------------|:------------|------------------:|
|             1 | Coca Cola 1.5L    | Alimentos   |              2347 |
|             2 | Pepsi 1.5L        | Limpieza    |              4973 |
|             3 | Sprite 1.5L       | Alimentos   |              4964 |


### clientes.xlsx — 100 filas x 5 columnas

| Campo | Tipo | Escala |
|---|---|---|
| `id_cliente` | int | Nominal |
| `nombre_cliente` | str | Nominal |
| `email` | str | Nominal |
| `ciudad` | str | Nominal |
| `fecha_alta` | datetime | Intervalo |


Muestra (3 filas):

|   id_cliente | nombre_cliente   | email                    | ciudad     | fecha_alta   |
|-------------:|:-----------------|:-------------------------|:-----------|:-------------|
|            1 | Mariana Lopez    | mariana.lopez@mail.com   | Carlos Paz | 2023-01-01   |
|            2 | Nicolas Rojas    | nicolas.rojas@mail.com   | Carlos Paz | 2023-01-02   |
|            3 | Hernan Martinez  | hernan.martinez@mail.com | Rio Cuarto | 2023-01-03   |


### ventas.xlsx — 120 filas x 6 columnas

| Campo | Tipo | Escala |
|---|---|---|
| `id_venta` | int | Nominal |
| `fecha` | datetime | Intervalo |
| `id_cliente` | int | Nominal |
| `nombre_cliente` | str | Nominal |
| `email` | str | Nominal |
| `medio_pago` | str | Nominal |


Muestra (3 filas):

|   id_venta | fecha      |   id_cliente | nombre_cliente   | email                     | medio_pago   |
|-----------:|:-----------|-------------:|:-----------------|:--------------------------|:-------------|
|          1 | 2024-06-19 |           62 | Guadalupe Romero | guadalupe.romero@mail.com | tarjeta      |
|          2 | 2024-03-17 |           49 | Olivia Gomez     | olivia.gomez@mail.com     | qr           |
|          3 | 2024-01-13 |           20 | Tomas Acosta     | tomas.acosta@mail.com     | tarjeta      |


### detalle_ventas.xlsx — 343 filas x 6 columnas

| Campo | Tipo | Escala |
|---|---|---|
| `id_venta` | int | Nominal |
| `id_producto` | int | Nominal |
| `nombre_producto` | str | Nominal |
| `cantidad` | int | Nominal |
| `precio_unitario` | int | Razón |
| `importe` | int | Nominal |


Muestra (3 filas):

|   id_venta |   id_producto | nombre_producto       |   cantidad |   precio_unitario |   importe |
|-----------:|--------------:|:----------------------|-----------:|------------------:|----------:|
|          1 |            90 | Toallas Húmedas x50   |          1 |              2902 |      2902 |
|          2 |            82 | Aceitunas Negras 200g |          5 |              2394 |     11970 |
|          2 |            39 | Helado Vainilla 1L    |          5 |               469 |      2345 |



## 3. Información del programa (CLI)
### 3.1 Objetivo
Permitir que cualquier usuario del equipo lea la documentación clave del proyecto desde la línea de comandos.

### 3.2 Funcionalidades
- Menú principal con 4 secciones de documentación.
- Validación de la entrada.
- Retorno al menú tras leer una sección.

### 3.3 Pasos del programa
1. Mostrar menú principal.
2. Capturar selección del usuario.
3. Validar la opción.
4. Desplegar el contenido de la sección correspondiente.
5. Esperar confirmación y volver al menú.

### 3.4 Pseudocódigo
```
INICIO
  CARGAR constantes de texto
  MIENTRAS True
    MOSTRAR menú
    LEER opcion
    SI opcion == 0 ENTONCES
      MOSTRAR despedida
      SALIR del bucle
    SI opcion EN {1,2,3,4} ENTONCES
      IMPRIMIR sección correspondiente
      ESPERAR Enter
    SINO
      MOSTRAR "Error: opción inválida"
  FIN MIENTRAS
FIN
```

### 3.5 Diagrama de flujo
```mermaid
flowchart TD
    A[Inicio] --> B[Mostrar menú principal]
    B --> C{Opción válida}
    C -- No --> B
    C -- Sí --> D[Despachar controlador de opción]
    D --> E{Opción}
    E -- 1 --> F[Mostrar Tema/Problema/Solución]
    E -- 2 --> G[Mostrar Dataset de referencia]
    E -- 3 --> H[Mostrar Información del programa]
    E -- 4 --> I[Mostrar Sugerencias y mejoras]
    F --> J[Esperar Enter y volver al menú]
    G --> J
    H --> J
    I --> J
    J --> B
    E -- 0 --> K[Salir]
    K --> L[Fin]
```

## 4. Sugerencias de IA (Gemini) y decisiones
Se consultó a una IA para proponer mejoras sobre la versión inicial del CLI. A continuación, un resumen de recomendaciones y decisiones:

### 4.1 Sugerencias **aceptadas** y justificación
- **Separar textos en constantes** para facilitar mantenimiento y pruebas. Mejora orden y reusabilidad.
- **Validar entrada** con control de rango y manejo de `ValueError`. Evita fallos por entradas no numéricas.
- **Añadir barra separadora y títulos** en cada pantalla. Aumenta legibilidad.
- **Incluir función de ayuda rápida (h)** con atajos. Mejora la descubribilidad.
- **Pausa tras mostrar cada sección** con “Presione Enter…”. Evita que el contenido se pierda en scroll.

### 4.2 Sugerencias **no aceptadas** y motivo
- **Uso de librerías externas para color** (p. ej., `colorama`). Se mantiene estándar sin dependencias.
- **Lectura directa de archivos Excel** desde el CLI. Reglas del sprint indican que el programa solo muestra texto interactivo.
- **Patrones orientados a objetos**. El requerimiento pide no usar clases.

## 5. Evidencia de mejoras en la versión corregida
- Mensajes de error más precisos.
- Atajos: números, `h` para ayuda, `q` para salir.
- Estructura de pantalla consistente con encabezados y separadores.
- Código con docstrings y funciones pequeñas y testeables.

## 6. Instrucciones de uso
1. Ejecutar `info_proyecto.py` para la **versión original**.
2. Ejecutar `info_proyecto_corregido.py` para la **versión corregida**.
3. Usar números del menú o `q` para salir (en la corregida).