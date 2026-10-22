---
id: HU-FIJ-238
title: "Especificación Funcional: Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-OP-01
  - RN-FIJ-OP-02
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Funcional: HU-FIJ-238 — Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Interactuar con el componente interactivo de mapas Google Maps para marcar la posición física del tramo de obra pública o ingresar sus coordenadas numéricas X/Y, autocompletando la Central telefónica (MDF), Jefatura y Zonal mediante intersección de polígonos KMZ, y gestionar la asignación de la Empresa Colaboradora de forma condicionada a la modalidad de acceso: en ruta estándar `/getRegItemOp` la EECC se autocompleta y bloquea por la central exigiendo estricta consistencia con la EECC del ItemPlan Madre (`RN-FIJ-OP-01`), mientras que en la ruta sin restricción `/getRegItemOp?zona=true` se habilita la selección manual libre sin bloqueo (`RN-FIJ-OP-02`).
* **Para:** Garantizar la precisión cartográfica del trazado de red, asegurar el cumplimiento contractual y la concordancia de la contrata adjudicataria respecto al expediente macro de ingeniería, y permitir la redistribución operativa de carga o atención de contingencias técnicas mediante la modalidad sin restricción autorizada.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En los proyectos de infraestructura de telecomunicaciones de Red Fija orientados a Obras Públicas, la determinación del punto geográfico exacto donde se ejecutarán los desvíos y tendidos de planta externa es un requisito indispensable para resolver la central telefónica (MDF), el área zonal de influencia y la jefatura técnica responsable.

La asignación territorial de las contratas en Telefónica se estructura mediante zonas de concesión y áreas de cobertura de centrales. En la modalidad ordinaria, el sistema impone que el tramo físico sea ejecutado por la misma contrata que financia la ingeniería en el ItemPlan Madre (`RN-FIJ-OP-01`), mientras que la modalidad de excepción permite habilitar acuerdos especiales de redistribución operativa (`RN-FIJ-OP-02`).

Esta capacidad funcional conforma la sección intermedia del formulario de registro y vincula la posición física en el territorio con la contrata responsable de la ejecución de obra.

### 2.1 Matriz de Componentes de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `pnlMapaGeoreferenciacion` | Contenedor Cartográfico | Sí | Visor Google Maps para ubicar y arrastrar el pin de la obra. Eventos `onClick` / `onDragEnd`. | Al interactuar, captura coordenadas X/Y y dispara resolución espacial asíncrona de polígonos KMZ. |
| `txtCoordX` | Cuadro Numérico | Sí | Longitud en formato WGS84 decimal (ej: `-77.0365`). Eventos `onInput` / `onBlur`. | Autocompletado desde mapa o digitado manual con máscara decimal. Dispara geocodificación inversa. |
| `txtCoordY` | Cuadro Numérico | Sí | Latitud en formato WGS84 decimal (ej: `-12.0464`). Eventos `onInput` / `onBlur`. | Autocompletado desde mapa o digitado manual con máscara decimal. Dispara geocodificación inversa. |
| `txtCentral` | Cuadro de Texto | Sí | Muestra el código y denominación de la Central telefónica (MDF). | **Bloqueado (solo lectura).** Resuelto automáticamente por intersección espacial KMZ de polígonos. |
| `txtJefatura` | Cuadro de Texto | Sí | Muestra la jefatura técnica responsable de la zona. | **Bloqueado (solo lectura).** Derivado de la central geográfica resuelta. |
| `txtZonal` | Cuadro de Texto | Sí | Muestra la zona geográfica operativa (ej: `LIMA`, `ZONAL NORTE`). | **Bloqueado (solo lectura).** Derivado de la central geográfica resuelta. |
| `txtEmpresaColaboradora` | Cuadro de Texto | Condicional | Muestra la Empresa Colaboradora de la central geográfica. | **Visible y bloqueado exclusivamente en ruta `/getRegItemOp`.** Autocompletado con la EECC de la central (`RN-FIJ-OP-01`). |
| `cboEmpresaColaboradora` | Selector Desplegable | Condicional | Selector interactivo de Empresa Colaboradora. Evento `onSelect`. | **Visible y editable exclusivamente en `/getRegItemOp?zona=true`.** Permite selección manual libre de contratas (`RN-FIJ-OP-02`). |
| `spnResolucionKmz` | Indicador de Carga | No | Indicador visual de cálculo de intersección espacial. | Activo mientras se consulta el polígono KMZ de la central en servidor. |
| `pnlGeorreferenciacion` | Panel Contenedor | Sí | Agrupa los componentes cartográficos y territoriales. | Sección intermedia responsiva del formulario de alta. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Autenticación y Autorización Centralizada):** Toda interacción con la sección cartográfica y servicios de zonificación exige token de sesión vigente con permiso de registro de obra pública (Permiso 284 para ruta estándar o Permiso 423 para ruta sin restricción). La falta de autenticación emite `MSG-FIJ-691` o `MSG-FIJ-692`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Las coordenadas geográficas X/Y y la central telefónica resuelta quedan inmutablemente vinculadas a la bitácora de auditoría al formalizarse el alta de la obra.
* **`RN-FIJ-001` (Control de Acceso por Módulo y SoD):** El acceso a la georreferenciación y registro de obras públicas está reservado exclusivamente a personal interno de Telefónica / Integratel (TDP). Las contratas externas (`TERRITORIO_INGENIERIA_CONTRATAS`) tienen prohibido el acceso a esta funcionalidad.
* **`RN-FIJ-002` (Trazabilidad y Auditoría de Estados de Obra):** La resolución territorial se audita en tiempo real para evitar asignaciones sobre áreas sin cobertura técnica de red fija.
* **`RN-FIJ-OP-01` (Consistencia de Contrata en Ruta Estándar):** En la ruta ordinaria `/getRegItemOp`, al procesar la obra, la Empresa Colaboradora (EECC) resuelta a partir de las coordenadas del mapa debe ser **estrictamente idéntica** a la EECC asignada al ItemPlan Madre seleccionado previamente en la sección superior. Si las contratas difieren, el sistema interrumpe la operación y despliega la alerta modal bloqueante:
  > *"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."*
* **`RN-FIJ-OP-02` (Excepción en Ruta Sin Restricción de Zona):** En la ruta `/getRegItemOp?zona=true` (acceso con permiso especial 423), la regla de concordancia obligatoria `RN-FIJ-OP-01` queda desactivada. El sistema permite al gestor seleccionar libremente la Empresa Colaboradora desde la lista desplegable `cboEmpresaColaboradora`, autorizando la discrepancia entre la central física y la contrata asignada para atender contingencias o redistribución de capacidad técnica.

### 3.2 Mensajería Oficial del Sistema

* `MSG-FIJ-702`: *"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."* (Alerta modal bloqueante por discrepancia de contratas en ruta estándar).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Alerta por expiración de token de sesión).
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* (Rechazo por falta de permiso RBAC 284 o 423).
* `MSG-FIJ-704`: *"Debe completar todos los campos obligatorios del formulario"* (Alerta al omitir coordenadas válidas).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Georreferenciación y Resolución Territorial de Contrata

```mermaid
flowchart TD
    Start(["🟢 Inicio: Selección de Madre completada en HU-FIJ-237"]) --> CheckVariant{"¿Variante de Ruta Técnica?"}
    
    CheckVariant -->|Ruta Estándar: /getRegItemOp| ModeStd["🔒 Modalidad Estándar (Permiso 284):<br>txtEmpresaColaboradora visible y bloqueado"]
    CheckVariant -->|Sin Restricción: /getRegItemOp?zona=true| ModeUnres["🔓 Modalidad Sin Restricción (Permiso 423):<br>cboEmpresaColaboradora visible y editable"]
    
    ModeStd --> UserInteracts["Gestor hace clic en Google Maps o digita Coord X / Coord Y"]
    ModeUnres --> UserInteracts
    
    UserInteracts --> UpdateCoords["Actualizar txtCoordX y txtCoordY en tiempo real"]
    UpdateCoords --> QueryKmz["Consultar intersección espacial de polígonos KMZ"]
    
    QueryKmz --> ResolveTerritory["Autocompletar txtCentral, txtJefatura y txtZonal"]
    
    ResolveTerritory --> EvalRoute{"¿Modalidad Activa?"}
    
    EvalRoute -->|Modalidad Estándar| ResolveEeccStd["Autocompletar txtEmpresaColaboradora con EECC de la Central"]
    ResolveEeccStd --> CompareEecc{"¿EECC Hijo == EECC Madre?<br>(RN-FIJ-OP-01)"}
    
    CompareEecc -->|Difieren| WarnMismatch["⚠️ Mostrar aviso preventivo en pantalla:<br>EECC difiere de la Madre"]
    WarnMismatch --> ReadyToValidate["Habilitar transición a datos operativos"]
    
    CompareEecc -->|Coinciden| MarkConsistent["✅ Consistencia territorial verificada"]
    MarkConsistent --> ReadyToValidate
    
    EvalRoute -->|Modalidad Sin Restricción| EnableComboEecc["Poblar cboEmpresaColaboradora con catálogo completo de contratas"]
    EnableComboEecc --> UserSelectsEecc["Gestor selecciona libremente la EECC deseada (RN-FIJ-OP-02)"]
    UserSelectsEecc --> ReadyToValidate
    
    ReadyToValidate --> EndReady(["🟢 Fin de Georreferenciación: Listo para Datos Operativos HU-FIJ-239"])
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura Visual del Panel Cartográfico (`pnlGeorreferenciacion`)

La sección intermedia del formulario se organiza en un esquema de dos columnas asimétricas dentro de una tarjeta institucional:

1. **Columna Izquierda (Visor Cartográfico Interactivo):**
   * Contenedor `pnlMapaGeoreferenciacion` con mapa satelital/calles de Google Maps centrado en territorio nacional.
   * Marcador de posición interactivo (pin rojo o azul) que se posiciona al hacer clic sobre cualquier vía pública o que se desplaza automáticamente si el usuario ingresa coordenadas numéricas.
   * Herramientas nativas de zoom, paneo y vista de satélite.

2. **Columna Derecha (Campos de Coordenadas y Metadatos Territoriales):**
   * **Fila 1 (Coordenadas):**
     * Campo `txtCoordX` (Longitud WGS84, ej: `-77.036521`).
     * Campo `txtCoordY` (Latitud WGS84, ej: `-12.046374`).
   * **Fila 2 (Central y Jefatura):**
     * Campo `txtCentral`: Cuadro bloqueado de solo lectura que muestra el código y nombre del nodo resuelto (ej: `CENTRAL MIRAFLORES - LIM-01`).
     * Campo `txtJefatura`: Cuadro bloqueado de solo lectura (ej: `JEFATURA LIMA SUR`).
   * **Fila 3 (Zonal y Empresa Colaboradora):**
     * Campo `txtZonal`: Cuadro bloqueado de solo lectura (ej: `LIMA`).
     * Componente condicional de Empresa Colaboradora:
       * **En `/getRegItemOp`:** Se visualiza el cuadro de texto bloqueado `txtEmpresaColaboradora` mostrando la contrata resuelta (ej: `DOMINION`). Si dicha contrata difiere de la asignada a la obra madre, se destaca con borde ámbar de advertencia visual.
       * **En `/getRegItemOp?zona=true`:** Se visualiza el selector desplegable interactivo `cboEmpresaColaboradora` con la lista de contratas autorizadas (`DOMINION`, `TECHTRONIC`, `CONFICA`, `COBRA`, `LARI`, etc.), permitiendo al operador cambiarla a discreción sin bloqueo.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Georreferenciación Exitosa y Consistencia de Contrata en Ruta Estándar
1. El gestor TDP accede a la ruta estándar `/getRegItemOp` y selecciona un ItemPlan Madre asociado a la contrata `DOMINION`.
2. Hace clic en el mapa sobre un punto geográfico ubicado en el distrito de Miraflores.
3. El sistema captura las coordenadas en `txtCoordX` (`-77.0298`) y `txtCoordY` (`-12.1215`).
4. El backend resuelve por intersección KMZ la central `MIRAFLORES`, jefatura `LIMA SUR`, zonal `LIMA` y asigna a la contrata `DOMINION`.
5. El campo `txtEmpresaColaboradora` muestra `DOMINION` en modo solo lectura.
6. Dado que la contrata coincide con la del ItemPlan Madre, la regla `RN-FIJ-OP-01` se satisface y el gestor continúa hacia los datos operativos sin obstáculos.

### Escenario 2: Detección y Bloqueo por Discrepancia de Contrata en Ruta Estándar (`RN-FIJ-OP-01`)
1. El gestor se encuentra en `/getRegItemOp` con un ItemPlan Madre asignado a `DOMINION`.
2. Marca coordenadas en el mapa dentro de una central atendida operativamente por `TECHTRONIC`.
3. El campo `txtEmpresaColaboradora` se autocompleta con `TECHTRONIC` en modo bloqueado.
4. Al intentar formalizar el guardado de la obra, el sistema intercepta la transacción y despliega la alerta modal bloqueante:
   > *"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."* (`MSG-FIJ-702`).
5. La obra no es registrada. Para subsanar el bloqueo, el operador debe reubicar el marcador en el mapa dentro de una zona atendida por `DOMINION`.

### Escenario 3: Asignación Libre de Contrata en Modalidad Sin Restricción de Zona (`RN-FIJ-OP-02`)
1. El gestor accede a la ruta `/getRegItemOp?zona=true` con permiso RBAC `423`.
2. Ha seleccionado un ItemPlan Madre cuya contrata asignada es `DOMINION`.
3. Marca en el mapa coordenadas pertenecientes a una central atendida por `TECHTRONIC`.
4. El componente de contrata se renderiza como el menú desplegable `cboEmpresaColaboradora`.
5. El gestor despliega el selector y elige `DOMINION` (o decide mantener `TECHTRONIC` por acuerdo de contingencia).
6. Al presionar "Guardar Datos", el sistema aplica la regla de excepción `RN-FIJ-OP-02`, omitiendo la validación de concordancia territorial y permitiendo el registro conforme de la obra.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-238 @smoke @happy_path
Escenario: Georreferenciación interactiva y coincidencia de contrata en ruta estándar
  Dado que el Gestor opera en la ruta estándar "/getRegItemOp" con permiso 284
  Y ha seleccionado un ItemPlan Madre asignado a la contrata "DOMINION"
  Cuando hace clic en el componente "pnlMapaGeoreferenciacion" sobre coordenadas correspondientes a la central "MIRAFLORES" atendida por "DOMINION"
  Entonces el sistema actualiza "txtCoordX" con la longitud y "txtCoordY" con la latitud
  Y resuelve y autocompleta "txtCentral" con "MIRAFLORES", "txtJefatura" y "txtZonal"
  Y autocompleta "txtEmpresaColaboradora" con "DOMINION" en modo bloqueado (solo lectura)
  Y el formulario valida que la contrata coincide con el ItemPlan Madre autorizando el avance operativo

@HU-FIJ-238 @negative @business_rule
Escenario: Bloqueo de transacción por discrepancia de contrata en ruta estándar
  Dado que el Gestor opera en la ruta estándar "/getRegItemOp" con un ItemPlan Madre asignado a "DOMINION"
  Cuando ingresa coordenadas en "txtCoordX" y "txtCoordY" que resuelven una central atendida por "TECHTRONIC"
  Y el sistema autocompleta "txtEmpresaColaboradora" con "TECHTRONIC"
  Y el usuario procede a presionar el botón de guardado
  Entonces el sistema bloquea inmediatamente la transacción
  Y despliega la alerta modal "MSG-FIJ-702": "La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."

@HU-FIJ-238 @exception @unrestricted_zone
Escenario: Habilitación de selector libre de contrata en modalidad sin restricción de zona
  Dado que el Gestor accede a la ruta "/getRegItemOp?zona=true" con permiso 423
  Y ha seleccionado un ItemPlan Madre asignado a "DOMINION"
  Cuando marca coordenadas en el mapa correspondientes a una central de cobertura "TECHTRONIC"
  Entonces el sistema presenta el selector desplegable "cboEmpresaColaboradora" habilitado y editable
  Cuando el usuario selecciona en "cboEmpresaColaboradora" la contrata "DOMINION"
  Entonces el sistema aplica el bypass de excepción territorial "RN-FIJ-OP-02"
  Y autoriza la continuidad de la transacción sin disparar la alerta "MSG-FIJ-702"

@HU-FIJ-238 @security @sod
Escenario: Rechazo de acceso a georreferenciación para usuarios de contrata externa
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta interactuar con el servicio de georreferenciación
  Cuando el sistema evalúa los privilegios del token JWT
  Entonces revoca la solicitud con código de error de autorización
  Y despliega el mensaje de seguridad "MSG-FIJ-692"
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Rutas Legacy:** `/getRegItemOp` (Permiso 284) y `/getRegItemOp?zona=true` (Permiso 423).
* **Controlador Legacy:** `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::getCoordCentral`.
* **Componente de Mapa Legacy:** Script `#map_canvas` con API v3 de Google Maps integrado monolíticamente en CodeIgniter 3.
* **Comportamiento As-Is Identificado:**
  * En la versión legacy, la carga de polígonos KMZ se realizaba mediante descarga directa de capas pesadas en el navegador del cliente, provocando cuelgues frecuentes de la pestaña web.
  * La validación de consistencia de contratas se ejecutaba tardíamente al momento de hacer submit, sin feedback visual reactivo durante la marcación cartográfica.
* **Mejora To-Be Implementada:**
  * Componente Angular 18+ con `@angular/google-maps` reactivo y desacoplado.
  * Resolución geoespacial delegada al backend mediante PostGIS con índices espaciales ultrarrápidos.
  * Prevención reactiva en la UI que resalta las discrepancias territoriales antes del guardado formal.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-GETREGITEMOP` (Registro de Itemplan Obras Públicas).
* **Historia Previa Requerida:**
  * `HU-FIJ-237` (Capacidad 1): Filiación de subproyecto y selección de ItemPlan Madre (proporciona la contrata de referencia de la madre).
* **Historia Sucesiva Inmediata:**
  * `HU-FIJ-239` (Capacidad 3): Validación de cronograma y alta transaccional en PRE-REGISTRO con pase automático a DISEÑO.
* **Dependencias de Catálogo Transversal:**
  * Módulo `usuarios` para resolución de permisos RBAC 284 y 423.
  * Capa geográfica de centrales y cobertura territorial de contratas.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:**
  - [x] Controles y eventos de interfaz normalizados bajo nomenclatura Java/.NET (`pnl`, `txt`, `cbo`, `spn`).
  - [x] Reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-OP-01`, `RN-FIJ-OP-02` integradas.
  - [x] Diagrama Mermaid nativo validado con sintaxis poka-yoke (sin caracteres especiales que corrompan el renderizado).
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación.

* **DoD Funcional:**
  - [ ] Visor Google Maps integrado en Angular 18+ con captura bidireccional de coordenadas.
  - [ ] Resolución de central, jefatura y zonal verificada mediante polígonos geoespaciales.
  - [ ] Comportamiento dual verificado: `txtEmpresaColaboradora` bloqueado en `/getRegItemOp` vs `cboEmpresaColaboradora` editable en `/getRegItemOp?zona=true`.
  - [ ] Alerta modal `MSG-FIJ-702` probada exitosamente en casos de discrepancia de contratas.
