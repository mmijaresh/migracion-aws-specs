---
id: "HU-FIJ-209"
title: "Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-207"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-12-02"
---

# HU-FIJ-209 — Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-209` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` |
| **Módulo Funcional** | HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`) |
| **Flujo Origen** | `FL-FIJ-RT-LIQUIOPEX` ([gestion_vr-bandeja_aprobacion_opex.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_BANDEJA_APROBACION_OPEX` (ID `296`, Padre `229`) |
| **Scopes OAuth2** | `fija:opex:approve`, `fija:vr:assign` |
| **Documentos Hermanos** | [HU-FIJ-209-funcional.md](HU-FIJ-209-funcional.md) \| [HU-FIJ-209-tecnica.md](HU-FIJ-209-tecnica.md) |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con atribuciones de aprobación en la Bandeja de Aprobación OPEX (`/liquiOpex`),
* **Quiero:** Hacer clic en el botón superior de la columna ACCIÓN (icono de círculo con check dentro) para desplegar el modal interactivo ("Ingrese vale de reserva"), capturar el código del Vale de Reserva validando que contenga exactamente 7 dígitos numéricos y validar el diálogo confirmatorio homologado TO BE ("¿Está seguro de asignar el vale de reserva?"),
* **Para:** Prevenir errores de digitación de vales de reserva en órdenes OPEX, erradicar la terminología anacrónica ("grafo") presente en el aplicativo legado y asegurar que solo códigos con formato homologado sean remitidos hacia la persistencia transaccional del sistema (`HU-FIJ-210`).

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** El código de Vale de Reserva capturado queda asociado unívocamente a la orden y no puede reasignarse a otra PTR. | N/A |
| `RN-GLO-002` | Seguridad | **Autenticación y Autorización RBAC / JWT:** La captura del VR solo procede bajo credenciales activas del Gestor TDP con Permiso DB 296 (`fija:opex:approve`, `fija:vr:assign`). Bloqueo absoluto para contratistas EECC (`SOD-FIJ-001`). | `MSG-FIJ-601` |
| `RN-FIJ-023` | Formato / Bloqueante | **Formato Estricto de Vale de Reserva (7 Dígitos Numéricos):** El código ingresado debe satisfacer estrictamente la expresión regular `^[0-9]{7}$`. No se admiten letras, espacios ni longitudes distintas a 7. | `MSG-FIJ-602` |

---

## Sección 3: Contratos de Interfaz, API y Componentes UI

### 3.1 Controles de Pantalla y Nomenclatura UI (Angular 18+)

| Control UI | Tipo | Función y Validación Reactiva |
| :--- | :--- | :--- |
| `btnAbrirAsignarVR` | Botón Fila | Botón superior en columna ACCIÓN (icono check verde). Dispara `onClick` para desplegar `mdlIngresoVR`. |
| `mdlIngresoVR` | Modal | Ventana emergente con backdrop estático. Título: "Ingrese vale de reserva". |
| `txtValeReserva` | Input Numérico | Campo de texto reactivo con placeholder `"ejm: 0000000"`. Máscara regex `^[0-9]{7}$`. Intercepta teclas no numéricas. |
| `btnContinuarVR` | Botón Acción | Valida formato de 7 dígitos. Si es válido abre `mdlConfirmacionVR`; si es inválido emite `MSG-FIJ-602`. |
| `btnCancelarVR` | Botón Acción | Descarta la operación, limpia el input y retorna a la grilla sin mutar el registro. |
| `lblAlertaFormatoVR` | Etiqueta | Alerta reactiva en rojo: *"El vale de reserva debe tener 7 dígitos."* (`MSG-FIJ-602`). |
| `mdlConfirmacionVR` | Modal Alerta | Diálogo confirmatorio TO BE: *"¿Está seguro de asignar el vale de reserva?"* (`MSG-FIJ-CNF-001`). |
| `btnConfirmarVR` | Botón Acción | Rotulado como **"Si, Asignar VR"** (corrige AS-IS "Si, Asignar Grafo"). Transfiere el control a `HU-FIJ-210`. |
| `btnDescartarConfirmacion`| Botón Acción | Rotulado como **"Cancelar"**. Cierra `mdlConfirmacionVR` y restaura `mdlIngresoVR` preservando el valor digitado. |

### 3.2 Endpoints de Soporte Backend (Spring Boot 3)
* `GET /api/v1/fija/gestion-vr/opex/po/{codigoPo}/estado-asignacion`: Verifica que la orden esté en estado `Pre-aprobado` (`estado_po = 2`) y que el usuario cuente con los scopes requeridos.
* `POST /api/v1/fija/gestion-vr/opex/vales-reserva/validar-formato`: Servicio ligero de validación sintáctica de formato y longitud de 7 dígitos.

---

## Sección 4: Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-209 @gestion_vr @modal_vr @despliegue_fija
Característica: Modal de Captura y Validación de Formato de Vale de Reserva en Proyectos OPEX

  @smoke @happy_path
  Escenario: Apertura de modal e ingreso conforme de Vale de Reserva de 7 dígitos
    Dado que el Gestor localiza una orden en estado "Pre-aprobado" en "/liquiOpex"
    Cuando hace clic en el botón superior "btnAbrirAsignarVR"
    Entonces el sistema despliega el modal "mdlIngresoVR" con el título "Ingrese vale de reserva"
    Y cuando el gestor ingresa "6543210" en "txtValeReserva" y presiona "btnContinuarVR"
    Entonces el sistema valida el formato de 7 dígitos (RN-FIJ-023)
    Y despliega el diálogo confirmatorio "mdlConfirmacionVR" con la pregunta "¿Está seguro de asignar el vale de reserva?"
    Y muestra el botón de confirmación "Si, Asignar VR".

  @negative @validation_length
  Escenario: Bloqueo por ingreso de Vale de Reserva con menos de 7 dígitos
    Dado que el gestor tiene abierto el modal "mdlIngresoVR"
    Cuando ingresa "12345" (5 dígitos) en "txtValeReserva" y pulsa "btnContinuarVR"
    Entonces el sistema bloquea el paso de confirmación
    Y muestra el mensaje de advertencia "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
    Y mantiene el modal abierto permitiendo la corrección del dato.

  @negative @validation_non_numeric
  Escenario: Bloqueo de ingreso de caracteres alfanuméricos
    Dado que el gestor interactúa con el campo "txtValeReserva"
    Cuando intenta tipear caracteres alfabéticos como "VR12345"
    Entonces el interceptor reactivo bloquea el ingreso de caracteres no numéricos.

  @alternative @cancel_step1
  Escenario: Cancelación de la captura en el primer paso
    Dado que el gestor abrió el modal "mdlIngresoVR"
    Cuando hace clic en el botón "btnCancelarVR"
    Entonces el sistema cierra la ventana modal descartando el texto digitado y retornando a la grilla sin cambios.

  @alternative @cancel_step2
  Escenario: Descarte en el diálogo confirmatorio (Paso 2)
    Dado que el gestor visualiza el diálogo confirmatorio "mdlConfirmacionVR"
    Cuando presiona el botón "Cancelar" ("btnDescartarConfirmacion")
    Entonces el sistema retorna al modal de captura "mdlIngresoVR" preservando el código digitado para su rectificación.
```

---

## Sección 5: Diagramas del Sistema, Evidencias Visuales y Trazabilidad

### 5.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo desde Grilla Principal (/liquiOpex)"]
        A(["🟢 Inicio: Grilla liquiOpex"]) --> B["Gestor localiza orden en estado 'Pre-aprobado'"]
        B --> C{"¿Gestor posee Permiso 296?"}
        C -- "No" --> D["🔴 Botón btnAbrirAsignarVR oculto o deshabilitado"]
        C -- "Sí" --> E["Clic en botón superior ACCIÓN (btnAbrirAsignarVR)"]
    end

    subgraph S2 ["2. Paso 1: Modal de Captura de Vale de Reserva"]
        E --> F["Desplegar modal mdlIngresoVR ('Ingrese vale de reserva')"]
        F --> G["Foco automático en txtValeReserva (Placeholder: 'ejm: 0000000')"]
        G --> H["Gestor digita caracteres en txtValeReserva"]
        H --> I{"¿Carácter es numérico [0-9]?"}
        I -- "No" --> J["Interceptor bloquea pulsación (Solo números permitidos)"]
        I -- "Sí" --> K["Aceptar dígito (Máximo 7 caracteres)"]
        K --> L{"¿Clic en btnCancelarVR?"}
        L -- "Sí" --> M["Cerrar modal, limpiar formulario y retornar a grilla"]
        L -- "No" --> N["Clic en btnContinuarVR"]
        N --> O{"¿Longitud exacta == 7 dígitos?"}
        O -- "No" --> P["Resaltar borde rojo + Mostrar MSG-FIJ-602 ('El vale de reserva debe tener 7 dígitos.')"]
        P --> G
    end

    subgraph S3 ["3. Paso 2: Diálogo Confirmatorio TO BE"]
        O -- "Sí" --> Q["Ocultar mdlIngresoVR y desplegar mdlConfirmacionVR"]
        Q --> R["Visualizar texto: '¿Está seguro de asignar el vale de reserva?' (MSG-FIJ-CNF-001)"]
        R --> S{"¿Decisión del Gestor?"}
        S -- "Clic en btnDescartarConfirmacion ('Cancelar')" --> T["Cerrar mdlConfirmacionVR y reabrir mdlIngresoVR con valor preservado"]
        T --> G
        S -- "Clic en btnConfirmarVR ('Si, Asignar VR')" --> U(["🏁 Cierre HU-FIJ-209: Disparar Transacción Backend HU-FIJ-210"])
    end
```

### 5.2 Referencias a Evidencias Visuales Locales
* **Bandeja y Botón de Acción:** ![Bandeja OPEX](assets/Bandeja%20de%20Aprobación%20OPEX.png)
* **Modal de Captura y Alerta de Confirmación:** ![Modal Aprobación](assets/Modal%20Aprobación.png)
* **Validación Reactiva de Formato:** ![Mensaje de Validación](assets/Mensaje%20de%20Validación.png)

### 5.3 Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Docs-as-Code) | Generación inicial oficial del entregable unificado HU-FIJ-209 con frontmatter YAML oficial, especificación funcional y técnica desacoplada. |
