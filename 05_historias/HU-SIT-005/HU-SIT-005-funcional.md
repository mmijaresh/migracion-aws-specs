---
id: HU-SIT-005-funcional
title: Especificación Funcional -- Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
status: Ready_for_Development
priority: High
---

# HU-SIT-005 -- Especificación Funcional
## Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos

---

## 1. Identificación y Descripción del Requerimiento

* **Código de Requerimiento:** `HU-SIT-005`
* **Módulo:** CÓDIGOS ÚNICOS > IMPORTADOR MASIVO
* **Roles Autorizados:** Gestor de Despliegue Móvil, Administrador de Infraestructura (`ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`)
* **Propósito:** Permitir la actualización masiva de atributos técnicos de sitios mediante la carga de archivos Excel (`.xlsx`) o CSV, validando su contenido a través de un asistente guiado de tres etapas (Carga, Validación, Confirmación) con verificación estricta contra catálogos oficiales y procesamiento seguro de filas válidas.

---

## 2. Flujo Operativo y Proceso de Negocio

El flujo se articula a través de un Wizard secuencial de tres pasos:

```mermaid
flowchart TD
    P1["🟢 Paso 1: Importar archivo<br>Seleccionar entidad (24 opciones) + Subir archivo"] --> ValTam{"¿Archivo válido?<br>Max 1 MB / 15,000 filas"}
    ValTam -- No --> MsgError["Mostrar error de formato o tamaño"]
    ValTam -- Sí --> P2["Paso 2: Verificar y validar<br>Mapeo dinámico de columnas + Validación"]
    P2 --> BotonVal["Presionar VERIFICAR Y VALIDAR"]
    BotonVal --> Grilla["Grilla de Resultados<br>Informativo: Cantidad de errores [N]"]
    Grilla --> Decision{"¿Existen registros OK?"}
    Decision -- No --> SoloErrores["Corregir archivo y reintentar"]
    Decision -- Sí --> P3["Paso 3: Confirmar e iniciar importación"]
    P3 --> Modal["Modal Confirmación: MSG-SIT-CNF-002"]
    Modal --> Ejecutar["Persistencia parcial de filas OK<br>Omisión automática de filas ERROR"]
    Ejecutar --> Final["🔴 Grilla de Estado Final<br>Toast de culminación: MSG-SIT-SUC-003"]
```

---

## 3. Asistente Guiado en Tres Pasos (Wizard)

### 3.1 Paso 1: "Importar archivo"
1. **Selector de Entidad ("¿Qué vas a actualizar?"):**
   - Ofrece 24 casuísticas de actualización: Fecha de baja, Estado/operatividad global, Código anterior/reubicado, Última fecha de tráfico, Leyenda de ubicación, Leyenda de torre, Leyenda de estación, Fecha de master plan, RAN sharing, Propietarios de servicios/rentas/suministros, Nombre de estación, etc.
2. **Descarga de Recursos:**
   - Botón `DESCARGAR CATALOGOS`: Genera archivo Excel con listas de valores oficiales según la entidad elegida.
   - Botón `DESCARGAR PLANTILLA BASE`: Genera la plantilla `.xlsx` estructurada con cabeceras estándar.
3. **Carga de Archivo:**
   - Admite extensiones `.xlsx` y `.csv` de hasta 1 MB (hasta 15,000 filas).
4. **Acción de Avance:**
   - Botón `CONTINUAR`: Valida preliminarmente el archivo y navega al Paso 2 emitiendo el mensaje `MSG-SIT-INF-005` ("Archivo procesado.").

### 3.2 Paso 2: "Verificar y validar"
1. **Mapeo Dinámico de Columnas:**
   - Despliega selectores para enlazar las columnas del archivo con los atributos del sistema.
   - La columna `Codigo Unico` es obligatoria e inmutable.
   - Cada columna secundaria cuenta con botón de descarte rápido (`x`) para omitir su importación.
2. **Acciones de Control:**
   - Botón `VERIFICAR Y VALIDAR`: Dispara el motor de reglas fila por fila.
   - Botón `EXPORTAR`: Permite descargar el reporte preliminar con las observaciones encontradas.
3. **Resumen y Grilla de Validación:**
   - Badge destacado: *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`).
   - Paginación estándar de 10 filas por vista.
   - Columnas: `Codigo Unico`, `Estado` (Badge verde `OK` o rojo `ERROR`), `Observación` (Detalle de la discrepancia).

### 3.3 Paso 3: "Confirmar e iniciar importación"
1. **Acción de Confirmación:**
   - Botón `CONFIRMAR Y COMENZAR IMPORTACIÓN`: Abre modal de confirmación `MSG-SIT-CNF-002`.
2. **Ejecución y Resultados:**
   - Aplica actualización exclusiva a los registros con estado `OK`.
   - Filas erróneas se conservan en la grilla final como `ERROR` para su trazabilidad.
   - Emisión de notificación Toast de éxito `MSG-SIT-SUC-003` con total de registros procesados.

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-032` [Existencia y Validación de Sitio]:** El Código Único debe existir previamente en Sites Inventory. Si no existe o corresponde a B&S no regularizado, se rechaza con `MSG-SIT-ERR-014`.
* **`RN-SIT-033` [Validación Estricta contra Catálogos]:** Textos descriptivos deben ser idénticos a los valores del catálogo descargable; variantes o errores tipográficos se rechazan con `MSG-SIT-ERR-015`.
* **`RN-SIT-034` [Obligatoriedad de Campos Clave]:** Código Único es obligatorio en toda carga. Si la plantilla contiene columnas de inspección (`Tipo inspección`, `Fecha inspección`), ambas son mandatorias (`MSG-SIT-ERR-016`). En plantillas sin inspección, los demás atributos son opcionales.
* **`RN-SIT-035` [Procesamiento Parcial Seguro]:** Solo se persisten filas `OK`. Errores puntuales no detienen la importación de los registros válidos.
* **`RN-SIT-036` [Bitácora de Auditoría de Importación Masiva]:** Todo cambio genera traza histórica indicando usuario, fecha/hora y canal `"IMPORTACIÓN MASIVA"`.

---

## 5. Matriz de Controles e Interacción de Interfaz

| Paso Wizard | Control | Tipo | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :--- | :---: | :--- |
| **Paso 1** | "¿Qué vas a actualizar?" | Selector | Sí | Filtra catálogo y plantilla descargables. |
| **Paso 1** | "DESCARGAR CATALOGOS" | Botón | No | Descarga Excel con valores válidos. |
| **Paso 1** | "DESCARGAR PLANTILLA BASE" | Botón | No | Descarga plantilla formateada para la entidad. |
| **Paso 1** | "Archivo (csv)" | Carga archivo | Sí | Valida formato `.xlsx`/`.csv` y tamaño <= 1 MB. |
| **Paso 1** | "CONTINUAR" | Botón | Sí | Pre-procesa y avanza a Paso 2. |
| **Paso 2** | Selectores de Columna | Mapeo | Sí (Código) | Asocia cabeceras; botón `x` omite columna. |
| **Paso 2** | "VERIFICAR Y VALIDAR" | Botón | Sí | Ejecuta validación de inventario y catálogos. |
| **Paso 2** | "EXPORTAR" | Botón | No | Descarga grilla de validación con observaciones. |
| **Paso 3** | "CONFIRMAR Y COMENZAR" | Botón | Sí | Abre modal y persiste registros válidos. |

---

## 6. Mensajes del Sistema

* `MSG-SIT-INF-005`: *"Archivo procesado."*
* `MSG-SIT-INF-006`: *"Tabla de resultados: Cantidad de errores: [N]"*
* `MSG-SIT-CNF-002`: *"¿Está seguro de iniciar la importación masiva de los registros validados?"*
* `MSG-SIT-SUC-003`: *"Se han actualizado correctamente [N] registros de Códigos Únicos."*
* `MSG-SIT-ERR-014`: *"No se pudo procesar ya que no existe o pertenece a BYS"*
* `MSG-SIT-ERR-015`: *"Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: [VALOR]"*
* `MSG-SIT-ERR-016`: *"Tipo inspección - Este campo es obligatorio"*

---

## 7. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Validación y procesamiento parcial de lote con registros conformes y erróneos
* **Dado que** el gestor carga una plantilla de "Leyenda de torre" con 10 registros (8 válidos y 2 con valores tipográficos no catalogados)
* **Cuando** presiona "VERIFICAR Y VALIDAR" en el Paso 2
* **Entonces** la grilla presenta 8 filas `OK` y 2 filas `ERROR` con badge rojo indicando `"Tabla de resultados: Cantidad de errores: 2"`
* **Y cuando** pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN" en el Paso 3
* **Entonces** el sistema actualiza únicamente los 8 sitios válidos, omite los 2 registros erróneos y emite el Toast `MSG-SIT-SUC-003`.

### Escenario 2: Omisión opcional de columnas en el Paso 2
* **Dado que** el archivo cargado contiene la columna "Mimetizado tipo"
* **Cuando** el usuario hace clic en el icono `x` del selector correspondiente en el Paso 2
* **Entonces** la columna queda deseleccionada y su contenido se ignora durante la validación y actualización.

---

## 8. Trazabilidad y Verificación Posterior

Tras la ejecución:
1. El gestor busca cualquiera de los sitios importados en la búsqueda de Códigos Únicos (`/uniquecodes`).
2. Comprueba en la ficha técnica (pestaña "Torre") que los nuevos valores coinciden con el archivo cargado.
3. Ingresa a la bitácora de auditoría (`/uniquecodes/logdetails/{codigo}`) y verifica que la transacción registra al usuario autenticado y el origen explícito `"IMPORTACIÓN MASIVA"`.

---

## 9. Evidencias Visuales

* **Paso 1 - Selección de Entidad y Archivo:** `pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`
* **Plantilla Excel - Leyenda de Torre:** `plantilla_ejemplo_actualizacion_leyenda_torre.png`
* **Paso 2 - Mapeo y Verificación:** `segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 3 - Resultados Finales:** `tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`
