# Instrucciones para IA (Gemini/Copilot)

Objetivo: Proponer mejoras **solo con funciones**, sin clases ni librerías externas, sobre un programa CLI que muestra documentación del proyecto.

## Contexto
- El script no debe leer archivos Excel; únicamente imprime textos interactivos.
- Se requieren: validación robusta, navegabilidad clara, mensajes consistentes y código legible.

## Lo que debes sugerir
1. Refactorizar a funciones pequeñas con nombres descriptivos.
2. Separar textos en constantes agrupadas.
3. Validar opción con control de rango y manejo de `ValueError`.
4. Añadir ayuda corta (`h`) y salida (`q`).
5. Mejorar formato: encabezados, separadores, alineación.
6. Escribir docstrings breves para cada función.
7. Mantener compatibilidad con Python 3.10+ y sin dependencias externas.

## Lo que **no** debes sugerir
- Clases u OOP.
- Librerías externas de color o UI.
- Conexión a bases de datos o lectura de Excel.

## Formato de respuesta esperado
- Lista de sugerencias priorizadas.
- Ejemplo de código de 10–30 líneas para ilustrar cada mejora.
- Tabla “Aceptadas / No aceptadas” con justificación corta.
