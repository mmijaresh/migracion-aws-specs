---
name: generar-historia-usuario
description: Activar cuando el usuario solicite generar, procesar o estructurar una Historia de Usuario (HU / US) completa en formato Markdown corporativo de 10 secciones a partir de un archivo de borrador/input y el glosario del sistema.
---

# Habilidad: Generación Automatizada de Historias de Usuario (10 Secciones)

Esta habilidad automatiza la creación de Historias de Usuario de estándar profesional para migraciones a AWS y nuevas arquitecturas de software. Procesa un archivo borrador (`[INPUT BRIEF]` o notas del funcional), consulta el glosario de reglas (`glosario-global.md`), inspecciona capturas visuales referenciadas y genera el entregable final de 10 secciones con diagramas Mermaid y criterios de aceptación en Gherkin.

---

## Flujo de Trabajo y Reglas de Ejecución

Cuando el usuario te indique generar una Historia de Usuario (proporcionando la ruta de un archivo de input o borrador):

### 1. Lectura de Insumos
1. **Identificar la ruta del archivo de entrada**:
   - Por defecto ubicado en `01_borradores/<nombre_archivo>.md` (o la ruta especificada por el usuario).
   - Lee el archivo utilizando `view_file`.
2. **Consultar el Glosario Global**:
   - Ubicado en `00_glosario/glosario-global.md` (o en la raíz del proyecto).
   - Lee el glosario para identificar las descripciones de las Reglas de Negocio (`RN-XXX`), Mensajes del Sistema (`MSG-XXX`) y catálogo técnico.
3. **Inspección de Referencias Visuales (si aplica)**:
   - Si el input referencia imágenes en `02_assets_capturas/` o similar, utiliza `view_file` sobre las imágenes para extraer campos de pantalla, estados, botones y tablas del sistema origen (Legacy).

---

### 2. Generación del Entregable (Estructura de 10 Secciones Obligatorias)

El documento de salida debe respetar **estrictamente** la estructura oficial de 10 secciones:
1. Declaración de la Historia (Como / Quiero / Para)
2. Descripción del Requerimiento (2.1 Detalle de la necesidad, 2.2 Solución funcional)
3. Consideraciones (Reglas RN expandidas, validaciones y excepciones)
4. Consideraciones Técnicas (Servicios/APIs, Parametrización/BD, Integraciones)
5. Dependencias (Historias, APIs, Configuraciones, Sistemas externos, Bloqueantes)
6. Diagramas, Flujos y/o Mockups (6.1 Flujo funcional con diagrama Mermaid nativo, 6.2 Mockup/Legacy)
7. Prototipos (Estados visuales, modales, campos)
8. Posibles Escenarios (Escenario 01 Happy Path, Escenario 02 Alternativo, Escenario 03 Error)
9. Criterios de Aceptación (Gherkin riguroso: Dado / Cuando / Entonces con mensajes MSG oficiales)
10. Referencias (Figma, Historias relacionadas, Servicios, Requerimiento origen)

---

### 3. Guardado del Entregable
- Escribe el archivo final generado en: `03_historias_generadas/<codigo_historia>.md`.
- Informa al usuario proporcionando el enlace al archivo Markdown generado.
