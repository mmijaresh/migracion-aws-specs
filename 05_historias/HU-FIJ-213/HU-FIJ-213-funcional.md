---
id: "HU-FIJ-213"
title: "Especificación Funcional: Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-211"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-213 — Especificación Funcional: Modal de Captura y Validación de Máscara de Vale de Reserva (7 Dígitos Numéricos) y Confirmación TO BE

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación CAPEX (`/liqui`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones de aprobación en la Bandeja de Aprobación CAPEX (`/liqui`),
* **Quiero:** Accionar el botón superior de aprobación (ícono de círculo con check dentro) en la columna ACCIÓN de una orden en estado "Pre-Aprobado", visualizar el modal "Ingrese vale de reserva", ingresar el código numérico bajo validación reactiva estricta de exactamente 7 dígitos y pasar al diálogo confirmatorio corregido TO BE ("¿Está seguro de asignar el vale de reserva?"),
* **Para:** Garantizar la consistencia y validez del formato de la reserva emitida por SAP ERP antes de su persistencia en base de datos, erradicando la ambigüedad terminológica del sistema anterior (que referenciaba erróneamente 'grafo') y preparando los parámetros validados para la transacción atómica de aprobación y sincronización.

---

## 2. Contexto Operativo y Alcance de Negocio

En la ejecución presupuestal de Planta Fija bajo modalidad de inversión de capital (CAPEX), la orden de compra o pedido de trabajo de materiales (PO de Materiales) requiere la asignación mandatoria de un identificador de Vale de Reserva (VR) generado en SAP ERP. Dicho identificador vincula las partidas y materiales aprobados con las existencias de almacén logístico nacional (`PR02`).

Para asegurar la calidad de datos y mitigar errores operativos de digitación humana, la interfaz de usuario implementa un flujo guiado de dos pasos con validación reactiva en tiempo real y confirmación explícita con la semántica de negocio correcta.

### 2.1 Premisas Operativas de Estado y Ciclo de Vida
* **Estado Requerido de la PO:** La orden PO debe encontrarse **estrictamente en estado "Pre-aprobado"** (`estado_po = 2`), siendo esta la condición indispensable para figurar en la bandeja de aprobación CAPEX (`/liqui`). En esta bandeja no se listan órdenes en otros estados.
* **Estado del ItemPlan:** A diferencia de la PO (que debe estar estrictamente en `"Pre-aprobado"`), el estado del ItemPlan asociado puede encontrarse en **cualquier estado operativo que no sea posterior a `"En Obra"`** (ej. `Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`), tal como se visualiza en la columna `ESTADO PLAN` de la grilla principal. El estado `"En Aprobación"` no es obligatorio; el límite es `"En Obra"` porque al pasar a `"Pre-Liquidado"` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
* **Ciclo de Vida Oficial de la PO (Mano de Obra y Materiales):** Toda PO (MO y MAT) transiciona por los 8 estados oficiales del dominio: `Registrado`, `Pre-aprobado`, `Aprobado`, `Liquidado`, `Validado`, `Certificado`, `Pre-cancelado` y `Cancelado`.
* **Formato Estricto de Vale de Reserva:** El código de VR debe cumplir unívocamente con la máscara numérica de exactamente 7 dígitos (`^[0-9]{7}$`).

### 2.2 Alcance de la Microhistoria `HU-FIJ-213`:
* **Dentro del Alcance:**
  * Habilitación e interacción sobre el botón superior de aprobación de la columna ACCIÓN (`btnAsignarVr`), representado visualmente por un círculo con un check dentro (✓) en la grilla `/liqui` (`HU-FIJ-211`).
  * Despliegue centrado del diálogo modal Paso 1: `"Ingrese vale de reserva"` (`mdlIngresoVr`) con backdrop estático que bloquea la interacción con la tabla subyacente.
  * Captura asistida mediante control reactivo `txtCodigoVr` con filtrado estricto de teclado para permitir únicamente dígitos numéricos `[0-9]`, longitud máxima de 7 caracteres y placeholder `"ejm: 0000000"`.
  * Validación reactiva al interactuar con `"CONTINUAR"` (`btnContinuarVr`): si la longitud es inferior a 7 dígitos o el campo está vacío, bloquea el avance, resalta el campo en estado de advertencia y presenta el mensaje oficial `MSG-FIJ-602` (`"El vale de reserva debe tener 7 dígitos."`).
  * Despliegue del diálogo modal Paso 2: Pop-up de confirmación TO BE (`mdlConfirmacionVr`) que sustituye los textos y botones anacrónicos del legado mediante la pregunta oficial: `"¿Está seguro de asignar el vale de reserva?"` (`MSG-FIJ-CNF-601`).
  * Despliegue del botón confirmatorio rotulado conforme al estándar TO BE: `"Si, Asignar VR"` (`btnConfirmarAsignacionVr`), erradicando la etiqueta legacy *"Si, asignar grafo!"*.
  * Botón `"Cancelar"` en Paso 2 (`btnCancelarConfirmacionVr`): cierra el diálogo confirmatorio y reabre el Paso 1 preservando el valor ingresado para su eventual corrección.
  * Botón `"CANCELAR"` en Paso 1 (`btnCancelarVr` o tecla ESC): descarta la captura, limpia el formulario reactivo y retorna a la grilla principal manteniendo la PO en estado "Pre-Aprobado".
* **Fuera del Alcance:**
  * La consulta y filtrado de la bandeja `/liqui` (gobernada en `HU-FIJ-211`).
  * La exportación y auditoría de materiales en layout logístico SAP de 16 columnas (gobernada en `HU-FIJ-212`).
  * La transacción atómica ACID de backend que persiste el VR, valida unicidad contra colisiones, conmuta la PO a "Aprobado", transiciona el ItemPlan a "En Obra", despacha a SIOM y notifica a SISEGO (gobernada en `HU-FIJ-214`).

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

La captura y asignación de Vales de Reserva en órdenes CAPEX está reservada exclusivamente a perfiles fiscalizadores y gestores acreditados de Telefónica del Perú (TDP).

### 3.1 Perfiles Oficiales Autorizados (Permiso DB 11 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Responsabilidad en el Flujo | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Operador Principal (Gestor TDP) | `fija:capex:approve`, `fija:vr:assign` |
| `124` | `TERRITORIO_PEX_GESTOR` | Territorio e Ingeniería PEX | Gestor Territorial PEX | `fija:capex:approve`, `fija:vr:assign` |
| `150` | `TERRITORIO_PEX_CERTIFICADOR` | Territorio e Ingeniería PEX | Certificador PEX | `fija:capex:approve`, `fija:vr:assign` |
| `151` | `TERRITORIO_PEX_HFC_OPERACIONES` | Territorio e Ingeniería PEX | Operaciones HFC/FTTH | `fija:capex:approve`, `fija:vr:assign` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Soporte Especializado Zonal | `fija:capex:approve`, `fija:vr:assign` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Soporte Transversal Despliegue | `fija:capex:approve`, `fija:support:manage` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Super-Usuario Operativo TI | `fija:admin:soporte`, `fija:capex:approve` |
| `4` | `ADMINISTRADOR` | Administración y Seguridad | Gobierno Global y Auditoría | `fija:admin:global`, `fija:system:audit` |

### 3.2 Matriz de Segregación de Funciones (SoD)
* **Empresas Colaboradoras (EECC):** Bloqueo total (`SOD-FIJ-001`). Los contratistas no tienen acceso a la bandeja `/liqui` ni a la asignación de reservas de almacén, preservando la independencia entre ejecución física y aprobación de recursos.

---

## 4. Diagrama de Navegación e Interacción Operativa

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo desde Grilla CAPEX (/liqui)"]
        A(["🟢 Inicio: Grilla /liqui"]) --> B["Gestor localiza orden PO en estado 'Pre-aprobado'"]
        B --> C{"¿Gestor posee Permiso DB 11 y Scope fija:vr:assign?"}
        C -- "No" --> D["🔴 Bloqueo SoD: HTTP 403 Forbidden"]
        C -- "Sí" --> E["Clic en botón superior ACCIÓN (btnAsignarVr)"]
    end

    subgraph S2 ["2. Paso 1: Captura y Validación de Máscara"]
        E --> F["Apertura modal mdlIngresoVr: 'Ingrese vale de reserva'"]
        F --> G["Gestor digita código en txtCodigoVr (máx. 7 dígitos)"]
        G --> H["Gestor hace clic en 'CONTINUAR' (btnContinuarVr)"]
        H --> I{"¿Cumple patrón estricto ^[0-9]{7}$?"}
        I -- "No" --> J["Muestra alerta MSG-FIJ-602: 'El vale de reserva debe tener 7 dígitos.'"]
        J --> G
        I -- "Sí" --> K["Cierra Paso 1 y abre Paso 2"]
    end

    subgraph S3 ["3. Paso 2: Diálogo Confirmatorio TO BE"]
        K --> L["Despliega mdlConfirmacionVr: '¿Está seguro de asignar el vale de reserva?'"]
        L --> M{"¿Decisión del Gestor?"}
        M -- "Cancelar" --> N["btnCancelarConfirmacionVr: Retorna a Paso 1 conservando valor digitado"]
        N --> G
        M -- "Si, Asignar VR" --> O["btnConfirmarAsignacionVr: Entrega control a HU-FIJ-214"]
    end

    subgraph S4 ["4. Cancelación y Descarte Limpio"]
        F --> P["Gestor presiona 'CANCELAR' (btnCancelarVr) o tecla ESC"]
        P --> Q["Limpia formulario reactivo y cierra modal"]
        Q --> R(["🟢 Retorno a grilla /liqui sin alteración de estado"])
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

### 5.1 Catálogo de Elementos e Identificadores de Pantalla

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnAsignarVr` | Botón de Fila (Ícono Círculo con Check) | Sí | Abre modal de captura de VR en la columna ACCIÓN (botón superior), dispara `onClick`. | Habilitado exclusivamente si la PO está en estado "Pre-aprobado" (`estado_po = 2`). Representado visualmente por un círculo con un check dentro (✓). Abre `mdlIngresoVr`. |
| `mdlIngresoVr` | Diálogo Modal Emergente | Sí | Contenedor Paso 1: "Ingrese vale de reserva". | Modal centrado con backdrop estático, bloquea la interacción con la grilla principal. |
| `txtCodigoVr` | Cuadro de Texto / Input Numérico | Sí | Captura el código numérico de VR, dispara `onInput` / `onPaste`. | Máscara numérica reactiva `^[0-9]{7}$`, placeholder `"ejm: 0000000"`, longitud máxima restringida a 7 caracteres (`maxLength="7"`). |
| `lblMensajeErrorVr` | Etiqueta de Alerta | No | Muestra advertencia de formato en tiempo real. | Se visualiza en color de alerta si la cadena ingresada contiene menos de 7 dígitos al presionar "CONTINUAR". |
| `btnContinuarVr` | Botón de Acción Principal | Sí | Valida longitud y avanza al Paso 2, dispara `onClick`. | Evalúa validación reactiva. Si la longitud es distinta a 7 dígitos, bloquea el avance y despliega `MSG-FIJ-602`. Si es válido, avanza al Paso 2. |
| `btnCancelarVr` | Botón de Acción Secundario | Sí | Cancela la captura y cierra el modal, dispara `onClick`. | Descarta el formulario, limpia `txtCodigoVr` y retorna a la grilla sin modificar la orden. |
| `mdlConfirmacionVr` | Diálogo Pop-up Secundario | Sí | Contenedor Paso 2: Diálogo confirmatorio TO BE. | Despliega la pregunta corregida TO BE con backdrop estático. |
| `lblMensajeConfirmacion` | Etiqueta de Texto | Sí | Texto oficial corregido TO BE. | **"¿Está seguro de asignar el vale de reserva?"** (`MSG-FIJ-CNF-601`). Sustituye la ambigüedad legacy referida al 'grafo'. |
| `btnConfirmarAsignacionVr` / `btnConfirmarVR` | Botón de Aprobación Confirmatoria | Sí | Botón de confirmación transaccional, dispara `onClick`. | Rotulado mandatorio en TO BE: **"Si, Asignar VR"** (sustituye el legacy *"Si, asignar grafo!"*). Pasa el control transaccional a `HU-FIJ-214`. |
| `btnCancelarConfirmacionVr` | Botón de Acción Secundario | Sí | Retorna al Paso 1, dispara `onClick`. | Cierra el diálogo confirmatorio y reabre `mdlIngresoVr` conservando el valor digitado para rectificación. |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** El código de Vale de Reserva asignado y confirmado constituye un identificador inmutable vinculado unívocamente a la orden PO de materiales. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** La apertura del modal y la pre-validación de asignación de VR exige token JWT con scope `fija:vr:assign` y pertenencia a perfiles TDP acreditados. Bloqueo perimetral a contratas (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-023` | Formato / Bloqueante | **Formato y Longitud de Vale de Reserva:** El código de VR debe contener **exactamente 7 dígitos numéricos** (`^[0-9]{7}$`). Se rechaza cualquier valor de longitud menor o mayor a 7, así como caracteres alfanuméricos o espacios. | `MSG-FIJ-602` |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Despliegue |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-601` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente."* | Expiración o invalidez del token JWT al intentar interactuar con el modal. |
| `MSG-FIJ-602` | Advertencia | *"El vale de reserva debe tener 7 dígitos."* | Se despliega en el modal Paso 1 cuando el gestor presiona "CONTINUAR" con menos de 7 dígitos numéricos en `txtCodigoVr`. |
| `MSG-FIJ-CNF-601` | Confirmación | *"¿Está seguro de asignar el vale de reserva?"* | Texto central del diálogo confirmatorio Paso 2 (TO BE), corrigiendo la errónea referencia a 'grafo' del sistema anterior. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-FIJ-213 @smoke @happy_path
Escenario: Captura conforme de Vale de Reserva de 7 dígitos y despliegue de confirmación TO BE
  Dado que el Gestor de Integratel visualiza una orden en estado "Pre-Aprobado" en la grilla "/liqui"
  Cuando hace clic en el botón superior "btnAsignarVr" (ícono de círculo con check dentro) de la columna ACCIÓN
  Entonces se despliega el modal "mdlIngresoVr" con título "Ingrese vale de reserva"
  Y el gestor digita el código numérico "0101013" y presiona "btnContinuarVr"
  Entonces el sistema valida que la cadena cumple exactamente con la máscara de 7 dígitos numéricos
  Y oculta el modal del Paso 1
  Y despliega el diálogo confirmatorio "mdlConfirmacionVr" con la pregunta "¿Está seguro de asignar el vale de reserva?"
  Y presenta el botón de confirmación rotulado "Si, Asignar VR".

@HU-FIJ-213 @negative @validacion_formato
Escenario: Bloqueo de avance por código con longitud menor a 7 dígitos o caracteres inválidos
  Dado que el gestor se encuentra en el modal "mdlIngresoVr"
  Cuando ingresa "12345" (5 dígitos) o intenta ingresar caracteres alfabéticos
  Y hace clic en el botón "btnContinuarVr"
  Entonces el sistema intercepta el evento e impide la apertura del diálogo confirmatorio
  Y resalta el campo "txtCodigoVr" en estado de advertencia
  Y presenta el mensaje oficial "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
  Y mantiene el modal activo permitiendo la edición inmediata del valor.

@HU-FIJ-213 @alternative @retorno_paso1
Escenario: Retorno al Paso 1 desde el diálogo confirmatorio para rectificación
  Dado que el gestor se encuentra en el diálogo confirmatorio del Paso 2
  Cuando hace clic en el botón "btnCancelarConfirmacionVr" ("Cancelar")
  Entonces el sistema cierra el diálogo confirmatorio
  Y reabre el modal "mdlIngresoVr" del Paso 1 conservando el valor previamente ingresado
  Y permite al gestor modificar el código sin tener que reiniciar todo el flujo desde la grilla.

@HU-FIJ-213 @alternative @cancelacion_total
Escenario: Cancelación y descarte en Paso 1 sin afectación de estado
  Dado que el gestor tiene abierto el modal "mdlIngresoVr"
  Cuando presiona el botón "btnCancelarVr" ("CANCELAR") o presiona la tecla ESC
  Entonces el sistema cierra la ventana modal
  Y limpia el formulario reactivo
  Y retorna a la grilla "/liqui" manteniendo la orden en su estado "Pre-Aprobado" original.

@HU-FIJ-213 @security @sod
Escenario: Bloqueo de acceso a operador sin perfil o perteneciente a contrata EECC
  Dado que un usuario perteneciente a una contrata intenta invocar el modal de asignación de VR
  Cuando el sistema evalúa los permisos del usuario
  Entonces no despliega el botón "btnAsignarVr" en la interfaz
  Y si se intenta invocar directamente el endpoint, el API Gateway responde con código HTTP 403 Forbidden.
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

### 9.1 Botón de Aprobación en Columna ACCIÓN (AS IS vs. TO BE)
El botón superior de la columna ACCIÓN se representa mediante un **círculo con un check dentro** (✓), habilitado exclusivamente para órdenes en estado "Pre-aprobado".

![Botón de Aprobación](assets/Boton%20de%20aprobación.png)

### 9.2 Modal Paso 1: Ingreso de Vale de Reserva con Validación de 7 Dígitos
Ventana modal emergente que exige el ingreso de exactamente 7 dígitos numéricos (`RN-FIJ-023`).

![Mensaje de Validación](assets/Mensaje%20de%20validación.png)

### 9.3 Modal Paso 2: Diálogo Confirmatorio (Corrección TO BE)
En el sistema anterior se desplegaba erróneamente un mensaje alusivo al 'grafo'. En el modelo TO BE se corrige la etiqueta a **"¿Está seguro de asignar el vale de reserva?"** y el botón a **"Si, Asignar VR"**.

![Mensaje de Confirmación](assets/Mensaje%20de%20confirmación.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Generación inicial de la especificación funcional a partir del input brief `HU-FIJ-213-input.md`. Normalización de los dos pasos operativos de captura y validación reactiva de Vale de Reserva, corrección terminológica TO BE (`MSG-FIJ-CNF-601`, botón `"Si, Asignar VR"`), reglas de formato (`RN-FIJ-023`) y escenarios BDD. |
