---
id: HU-SIT-007-funcional
title: Especificación Funcional -- Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-043
  - RN-SIT-044
  - RN-SIT-045
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-048
status: Ready_for_Development
priority: High
---

# HU-SIT-007 -- Especificación Funcional
## Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-007`
* **Módulo:** CÓDIGOS ÚNICOS > IMPORTADOR MASIVO
* **Roles Autorizados:** Gestor de Operaciones, Administrador (`ROLE_OPERACIONES`, `ROLE_ADMIN`)
* **Propósito:** Permitir la actualización masiva de coordenadas WGS84, direcciones, jerarquía territorial en cascada (departamento, provincia, distrito y centro poblado), altitud e inspecciones técnicas, así como la marcación regulatoria de proximidad a recintos penitenciarios.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Carga de Archivo de Ubicación / Penitenciario"]) --> Selector{"Casuística Elegida"}

    Selector -- "Leyenda de Ubicación" --> ValCoords{"¿Coordenadas Perú y msnm > 0?"}
    ValCoords -- No --> ErrCoords["🔴 Error MSG-SIT-ERR-032 / 033"]
    ValCoords -- Sí --> ValUbigeo{"¿Cascada Depto/Prov/Dist Conforme?"}
    ValUbigeo -- No --> ErrUbigeo["🔴 Error MSG-SIT-ERR-034"]
    ValUbigeo -- Sí --> CheckCP{"¿Centro Poblado vacío?"}
    CheckCP -- Sí --> Inferencia["Inferencia de Centro Poblado más próximo (5 km)"]
    CheckCP -- No --> OkUbic["🟢 Conforme (Inspección en rango 1990-hoy)"]
    Inferencia --> OkUbic

    Selector -- "Alrededor Penitenciario" --> ValPen{"¿Valor SI o NO?"}
    ValPen -- No --> ErrPen["🔴 Error MSG-SIT-ERR-040"]
    ValPen -- Sí --> OkPen["🟢 Conforme"]
```

---

## 3. Comportamiento Funcional de las Casuísticas

### 3.1 Casuística: "Leyenda de ubicación"
1. **Campos del Archivo:**
   - `Codigo Unico` (Mandatorio e inmutable).
   - `Dirección` (Texto libre descriptivo).
   - `Latitud` y `Longitud` (Formato decimal con punto, referenciado a WGS84 dentro del territorio nacional).
   - `Altitud (msnm)` (Número entero positivo).
   - `Departamento`, `Provincia`, `Distrito` (Valores conformes a la jerarquía oficial UBIGEO).
   - `Centro Poblado` (Opcional; si viene vacío se auto-resuelve por proximidad geográfica).
   - `Tipo inspección` y `Fecha inspección` (Mandatorios en esta plantilla).
2. **Inferencia Automática de Centro Poblado:**
   - Si el archivo no provee centro poblado, el sistema analiza las coordenadas geográficas y enlaza el centro poblado oficial más cercano dentro de un radio de hasta 5 km. En caso de no hallar ninguno dentro de ese radio, asigna por defecto el nombre del distrito cabecera.

### 3.2 Casuística: "Alrededor penitenciarios"
1. **Propósito Regulatorio:**
   - Clasificar si la estación opera en zona de influencia carcelaria conforme a las directivas conjuntas de control radioeléctrico del MTC y el INPE.
2. **Validación:**
   - El archivo solo admite las opciones `'SI'` o `'NO'` en la columna correspondiente.

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-043` [Coordenadas WGS84 y Altitud]:** Coordenadas deben ubicarse estrictamente en Perú (Lat: -18.5 a 0.0, Long: -81.5 a -68.5). La altitud debe ser positiva (`MSG-SIT-ERR-032`, `MSG-SIT-ERR-033`).
* **`RN-SIT-044` [Validación en Cascada UBIGEO]:** La provincia debe pertenecer al departamento indicado, y el distrito a la provincia señalada (`MSG-SIT-ERR-034`).
* **`RN-SIT-045` [Inferencia Espacial de Centro Poblado]:** Auto-asignación de centro poblado por proximidad de hasta 5 km cuando el dato venga omitido en la carga.
* **`RN-SIT-046` [Rango Válido de Inspección]:** La fecha de inspección técnica debe situarse entre el año 1990 y la fecha actual (`MSG-SIT-ERR-037`).
* **`RN-SIT-047` [Persistencia de Inspección Técnica]:** Toda actualización de ubicación genera automáticamente una entrada en la bitácora de inspecciones técnicas del sitio.
* **`RN-SIT-048` [Valores de Alrededor Penitenciario]:** Solo se permiten los valores normalizados `'SI'` o `'NO'` (`MSG-SIT-ERR-040`).

---

## 5. Mensajes del Sistema

* `MSG-SIT-ERR-032`: *"Coordenadas geográficas fuera del marco territorial de Perú (Latitud: [-18.5, 0.0], Longitud: [-81.5, -68.5])."*
* `MSG-SIT-ERR-033`: *"La altitud sobre el nivel del mar debe ser un número entero mayor a cero."*
* `MSG-SIT-ERR-034`: *"Inconsistencia territorial: El distrito no corresponde a la provincia y departamento seleccionados."*
* `MSG-SIT-ERR-037`: *"Fecha de inspección inválida: debe estar comprendida entre el año 1990 y la fecha actual."*
* `MSG-SIT-ERR-040`: *"El campo Alrededor penitenciarios solo admite los valores 'SI' o 'NO'."*

---

## 6. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Inferencia automática de centro poblado omitido
* **Dado que** el gestor sube una plantilla de "Leyenda de ubicación" para el sitio `LI07395` con centro poblado vacío y coordenadas válidas en Surco, Lima
* **Cuando** ejecuta la verificación del Paso 2
* **Entonces** el sistema resuelve el centro poblado más próximo dentro del radio de 5 km
* **Y** la fila se marca con badge `OK` mostrando el centro poblado resuelto.

### Escenario 2: Rechazo por incoherencia en jerarquía territorial UBIGEO
* **Dado que** una fila especifica Departamento: `AREQUIPA` y Distrito: `MIRAFLORES (LIMA)`
* **Cuando** se ejecuta la validación del Paso 2
* **Entonces** la fila se marca con `ERROR` y mensaje `MSG-SIT-ERR-034`.

---

## 7. Evidencias Visuales

* **Paso 1 Selección de Ubicación/Penitenciario:** `pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 2 Validación Territorial:** `segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 3 Resultados de Georreferenciación:** `tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`
