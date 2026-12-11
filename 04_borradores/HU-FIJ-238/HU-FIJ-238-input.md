---
id: "HU-FIJ-238"
title: "Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-GETREGITEMOP"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/registro_itemplan_op_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-237"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-OP-01"
  - "RN-FIJ-OP-02"
legacy_reference:
  routes:
    - "/getRegItemOp"
    - "/getRegItemOp?zona=true"
  permission_db_id:
    standard: 284
    unrestricted: 423
  endpoint: "controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::getCoordCentral"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-238`  
> **Flujo Origen:** `FL-FIJ-RT-GETREGITEMOP`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-238` (✅ Entregado)
* **Título de la Historia:** Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Registro de Itemplan OP (`/getRegItemOp` y `/getRegItemOp?zona=true`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Interactuar con el mapa cartográfico interactivo de Google Maps para marcar la posición física del tramo de obra o ingresar sus coordenadas X/Y, autocompletando la Central, Jefatura y Zonal mediante intersección de polígonos KMZ, y gestionar la asignación de la Empresa Colaboradora de forma condicionada a la modalidad de acceso: en ruta estándar `/getRegItemOp` la EECC se autocompleta y bloquea por la central exigiendo estricta consistencia con la EECC del ItemPlan Madre (`RN-FIJ-OP-01`), mientras que en la ruta sin restricción `/getRegItemOp?zona=true` se habilita la selección manual libre sin bloqueo (`RN-FIJ-OP-02`), (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la precisión espacial de la infraestructura desplegada, asegurar la correspondencia contractual de contratas adjudicadas y flexibilizar la asignación operativa en escenarios de contingencia o redistribución de carga técnica. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * **Modalidad Estándar (`/getRegItemOp` - Permiso DB `284`):**
    * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`).
    * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`).
    * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`).
    * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`).
    * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`).
    * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`) / `TI_SOPORTE` (ID `149`).
  * **Modalidad Sin Restricción de Zona (`/getRegItemOp?zona=true` - Permiso DB `423`):**
    * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`).
    * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`).
    * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`).
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Sin acceso a formulario (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Estándar:** `fija:registro_itemplan_op:standard` (Permiso 284).
  * **Scope Sin Restricción:** `fija:registro_itemplan_op:unrestricted_zone` (Permiso 423).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** El campo de EECC se renderiza como elemento de solo lectura `txtEmpresaColaboradora` si la ruta es `/getRegItemOp`, o como elemento interactivo `cboEmpresaColaboradora` si la URL contiene `?zona=true` y el usuario cuenta con el permiso `423`.
* **Comportamiento en Backend (Spring Boot 3):** Al procesar la validación territorial, el microservicio evalúa la cabecera de autorización; si el token carece del scope de excepción y la EECC del hijo difiere de la madre, rechaza con `HTTP 422 Unprocessable Entity` (`MSG-FIJ-702`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La asignación territorial de contratas en Telefónica se estructura por zonas de concesión y áreas de influencia de centrales telefónicas (MDF). En la ruta ordinaria, el sistema impone que el tramo físico sea ejecutado por la misma contrata que financia la ingeniería en el ItemPlan Madre (`RN-FIJ-OP-01`), mientras que la ruta de excepción permite habilitar acuerdos especiales de redistribución operativa (`RN-FIJ-OP-02`).
* **Paso previo en la operación:** Filiación del subproyecto e ItemPlan Madre completada en la sección superior (`HU-FIJ-237`).
* **Paso posterior en la operación:** Con la ubicación resuelta y la EECC validada, el operador captura los datos operativos de cronograma y ejecuta el guardado definitivo (`HU-FIJ-239`).
* **Premisas de Estado:** El mapa se inicializa centrado en coordenadas del territorio peruano. La marcación geográfica o ingreso manual de coordenadas X/Y es mandatorio para resolver central y zonal.
* 🚫 **Fuera de Alcance:** La selección del ItemPlan Madre (cubierto en `HU-FIJ-237`), y la validación de cronograma, generación de código aleatorio y modal de confirmación con check verde (cubierto en `HU-FIJ-239`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan obligatoriamente la convención de prefijos Java/.NET (`pnl`, `txt`, `cbo`, `lbl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlMapaGeoreferenciacion` | Contenedor Cartográfico | Sí | Visor Google Maps para ubicar y arrastrar el pin de la obra. Evento `onClick` / `onDragEnd`. | Al interactuar, captura coordenadas X/Y y dispara resolución KMZ. | ✅ Entregado |
| `txtCoordX` | Cuadro Numérico | Sí | Longitud en formato WGS84 decimal (ej: `-77.0365`). Evento `onInput` / `onBlur`. | Autocompletado desde mapa o digitado manual con máscara decimal. Dispara geocodificación inversa. | ✅ Entregado |
| `txtCoordY` | Cuadro Numérico | Sí | Latitud en formato WGS84 decimal (ej: `-12.0464`). Evento `onInput` / `onBlur`. | Autocompletado desde mapa o digitado manual con máscara decimal. Dispara geocodificación inversa. | ✅ Entregado |
| `txtCentral` | Cuadro de Texto | Sí | Muestra el código y denominación de la Central telefónica (MDF). | **Bloqueado (solo lectura).** Resuelto automáticamente por intersección espacial KMZ. | ✅ Entregado |
| `txtJefatura` | Cuadro de Texto | Sí | Muestra la jefatura técnica responsable de la zona. | **Bloqueado (solo lectura).** Derivado de la central geográfica. | ✅ Entregado |
| `txtZonal` | Cuadro de Texto | Sí | Muestra la zona geográfica operativa (ej: `LIMA`, `ZONAL NORTE`). | **Bloqueado (solo lectura).** Derivado de la central geográfica. | ✅ Entregado |
| `txtEmpresaColaboradora` | Cuadro de Texto | Condicional | Muestra la Empresa Colaboradora de la central geográfica. | **Visible y bloqueado exclusivamente en ruta `/getRegItemOp`.** Autocompletado con la EECC de la central (`RN-FIJ-OP-01`). | ✅ Entregado |
| `cboEmpresaColaboradora` | Selector Desplegable | Condicional | Selector interactivo de Empresa Colaboradora. Evento `onSelect`. | **Visible y editable exclusivamente en `/getRegItemOp?zona=true`.** Permite selección manual libre de contratas (`RN-FIJ-OP-02`). | ✅ Entregado |
| `spnResolucionKmz` | Spinner de Progreso | No | Indicador visual de cálculo de intersección espacial. | Activo mientras se consulta el polígono KMZ de la central en backend. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Token JWT vigente con scope correspondiente según la ruta invocada. | Seguridad |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las coordenadas y la central resuelta se registran inmutablemente en la auditoría de la obra. | Trazabilidad |
| `RN-FIJ-001` | Control de Acceso por Módulo y SoD | Prohibición estricta a usuarios EECC para interactuar con el formulario. | SoD |
| `RN-FIJ-OP-01` | Consistencia de Contrata en Ruta Estándar | En `/getRegItemOp`, al guardar la obra, la EECC resuelta por coordenadas debe ser idéntica a la EECC del ItemPlan Madre (`eecc_hijo == eecc_madre`). Si no coinciden, bloquea con `MSG-FIJ-702`. | Control Bloqueante |
| `RN-FIJ-OP-02` | Excepción en Ruta Sin Restricción de Zona | En `/getRegItemOp?zona=true`, la validación de consistencia contrata madre vs hijo queda desactivada, permitiendo asignación libre sin bloqueo. | Excepción Operativa |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-702`: `"La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."` (Disparado en ruta estándar si las coordenadas resuelven una contrata distinta a la asignada en el ItemPlan Madre).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad de token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento de acceso no autorizado sin Permiso 284/423).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlMapaGeoreferenciacion` (Visor Cartográfico Google Maps):**
  * *Función Operativa:* Captura la ubicación física precisa del tramo de obra.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el mapa o arrastre del marcador (`onDragEnd`).
  * *Validación y Reglas Asociadas:* Actualiza los campos numéricos `txtCoordX` y `txtCoordY`. Emite petición asíncrona hacia el servicio de zonificación KMZ.
  * *Feedback Visual al Usuario:* Marcador de chincheta azul interactivo posicionado sobre la coordenada seleccionada.

* **`txtEmpresaColaboradora` (Control Bloqueado en Ruta Estándar):**
  * *Función Operativa:* Muestra la contrata derivada de la central territorial en `/getRegItemOp`.
  * *Evento / Acción Disparadora:* Resolución automática del backend tras evaluar KMZ.
  * *Validación y Reglas Asociadas:* Al accionar el guardado, el sistema evalúa `RN-FIJ-OP-01`. Si no coincide con la contrata del ItemPlan Madre, despliega la alerta modal `MSG-FIJ-702`.
  * *Feedback Visual al Usuario:* Campo de solo lectura sombreado. Si difiere de la madre, se resalta preventivamente con borde ámbar.

* **`cboEmpresaColaboradora` (Selector Desplegable en Ruta Sin Restricción):**
  * *Función Operativa:* Permite al gestor facultado (`Permiso 423`) asignar manualmente cualquier contrata activa autorizada en `/getRegItemOp?zona=true`.
  * *Evento / Acción Disparadora:* Evento `onSelect` al cambiar de opción.
  * *Validación y Reglas Asociadas:* Aplica el bypass de excepción `RN-FIJ-OP-02`, autorizando la discrepancia entre la central física y la contrata asignada.
  * *Feedback Visual al Usuario:* Selector habilitado con catálogo completo de contratas de Red Fija.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Sección intermedia del formulario con diseño en dos columnas: columna izquierda con visor interactivo de mapa (`google-map`) y columna derecha con inputs de coordenadas y metadatos territoriales resueltos.
* **Manejo de Estado Reactivo:** Integración del SDK `@angular/google-maps`. Los cambios de coordenadas emiten un Subject reactivo con operador `debounceTime(300)` para evitar sobrecarga de consultas al endpoint geográfico.
* **Flujo de Interacción:**
  1. El gestor hace clic sobre el punto exacto de la vía pública donde se ejecutará el tramo de obra.
  2. El mapa coloca la chincheta y autocompleta longitud y latitud en `txtCoordX` y `txtCoordY`.
  3. El backend retorna la central, jefatura y zonal correspondientes.
  4. En ruta estándar, se autocompleta la EECC de forma bloqueada; en ruta sin restricción, el combo EECC queda editable para selección manual.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-238 @smoke @happy_path
Escenario: Georreferenciación exitosa y coincidencia de contrata en modalidad estándar
  Dado que el Gestor opera en la ruta estándar "/getRegItemOp" con permiso 284
  Y ha seleccionado un ItemPlan Madre asignado a la contrata "DOMINION"
  Cuando hace clic en el mapa Google Maps sobre coordenadas pertenecientes a una central atendida por "DOMINION"
  Entonces el sistema autocompleta "txtCoordX" y "txtCoordY"
  Y resuelve y despliega la Central, Jefatura y Zonal correspondientes
  Y autocompleta el campo "txtEmpresaColaboradora" con "DOMINION" en modo bloqueado
  Y autoriza la transición hacia la sección de datos operativos sin alertas

@HU-FIJ-238 @negative @business_rule
Escenario: Bloqueo de consistencia de contrata en modalidad estándar
  Dado que el Gestor opera en "/getRegItemOp" con un ItemPlan Madre asignado a "DOMINION"
  Cuando marca en el mapa coordenadas que resuelven una central atendida por "TECHTRONIC"
  Y el sistema autocompleta "txtEmpresaColaboradora" con "TECHTRONIC"
  Y el usuario intenta proceder con el guardado
  Entonces el sistema bloquea la transacción
  Y despliega la alerta modal "MSG-FIJ-702": "La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre."

@HU-FIJ-238 @exception @unrestricted_zone
Escenario: Asignación libre de EECC en modalidad sin restricción de zona
  Dado que el Gestor accede a "/getRegItemOp?zona=true" con permiso 423
  Y ha seleccionado un ItemPlan Madre asignado a "DOMINION"
  Cuando marca coordenadas en una central perteneciente a "TECHTRONIC"
  Entonces el sistema mantiene habilitado el menú desplegable "cboEmpresaColaboradora"
  Cuando el usuario selecciona manualmente la contrata "DOMINION" (o mantiene "TECHTRONIC")
  Entonces el sistema aplica la regla de excepción "RN-FIJ-OP-02"
  Y permite continuar el proceso de registro sin bloqueo por discrepancia territorial
```
