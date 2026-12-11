---
id: "HU-FIJ-209"
title: "Especificación Funcional: Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-207"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-209 — Especificación Funcional: Modal de Captura y Validación de Formato de Vale de Reserva (7 Dígitos Numéricos)

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones de aprobación en la Bandeja de Aprobación OPEX (`/liquiOpex`),
* **Quiero:** Hacer clic en el botón superior de la columna ACCIÓN (icono de círculo con check dentro) para desplegar una ventana modal interactiva ("Ingrese vale de reserva"), capturar el código del Vale de Reserva validando reactivamente que contenga exactamente 7 dígitos numéricos, y habilitar un diálogo confirmatorio homologado TO BE ("¿Está seguro de asignar el vale de reserva?"),
* **Para:** Prevenir inconsistencias y errores de digitación de vales de reserva en órdenes OPEX, erradicar la terminología anacrónica ("grafo") presente en el aplicativo legado y garantizar que únicamente códigos con máscara estrictamente validada sean remitidos hacia la persistencia transaccional del sistema.

---

## 2. Contexto Operativo y Alcance de Negocio

En los proyectos con financiamiento OPEX (Gasto Operativo), el **Vale de Reserva (VR)** constituye el identificador presupuestal y de abastecimiento de 7 caracteres numéricos emitido por los sistemas de almacén y logística corporativa. Dicho código habilita formalmente la entrega física y el consumo de materiales por parte de la Empresa Colaboradora (EECC) asignada a la orden de trabajo.

La presente microhistoria (`HU-FIJ-209`) se focaliza en la experiencia de usuario (UX/UI) y la validación en dos pasos seguros dentro de la interfaz web institucional (Angular 18+), conectando la inspección previa de la grilla (`HU-FIJ-207` / `HU-FIJ-208`) con la transacción definitiva de backend (`HU-FIJ-210`).

### Alcance de la Microhistoria `HU-FIJ-209`:

* **Dentro del Alcance:**
  * Despliegue del diálogo modal de captura (`mdlIngresoVR`) al pulsar el botón interactivo superior de la columna ACCIÓN (`btnAbrirAsignarVR`) en una orden en estado `Pre-aprobado`.
  * Bloqueo reactivo en tiempo real ante la pulsación de caracteres alfabéticos, espacios o caracteres especiales en el control de entrada (`txtValeReserva`).
  * Validación estricta de longitud y formato (`RN-FIJ-023`): exactamente 7 dígitos numéricos (`^[0-9]{7}$`).
  * Emisión visual de advertencia y borde resaltado en rojo ante longitudes incorrectas (`MSG-FIJ-602`: *"El vale de reserva debe tener 7 dígitos."*).
  * Despliegue del diálogo modal de confirmación (`mdlConfirmacionVR`) con texto homologado TO BE: *"¿Está seguro de asignar el vale de reserva?"* (`MSG-FIJ-CNF-001`).
  * Botón de confirmación final rotulado inequívocamente como **"Si, Asignar VR"** (`btnConfirmarVR`), erradicando la terminología legada anacrónica ("Si, Asignar Grafo").
  * Retorno asistido al modal de captura con preservación del texto digitado en caso de cancelación del diálogo confirmatorio (`btnDescartarConfirmacion`).
  * Cancelación y descarte total de la operación desde el modal de captura (`btnCancelarVR`), retornando a la grilla sin mutar el registro.
* **Fuera del Alcance:**
  * La consulta y el filtrado general de la grilla de órdenes OPEX (gobernado en `HU-FIJ-207`).
  * La descarga y auditoría de la planilla de materiales valorizados (gobernado en `HU-FIJ-208`).
  * La persistencia transaccional en base de datos, mutación de estado a `Aprobado` / `En Obra`, débito presupuestal y auditoría en `log_planobra_po` (gobernado en `HU-FIJ-210`).

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

La captura y asignación de Vales de Reserva sobre órdenes OPEX está reservada exclusivamente a perfiles auditores del mandante Telefónica del Perú (TDP).

### 3.1 Perfiles Autorizados (Permiso DB 296 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Responsabilidad en el Flujo | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Operador Principal (Gestor TDP) | `fija:opex:approve`, `fija:vr:assign` |
| `124` | `TERRITORIO_PEX_GESTOR` | Territorio e Ingeniería PEX | Gestor Territorial PEX | `fija:opex:approve`, `fija:vr:assign` |
| `150` | `TERRITORIO_PEX_CERTIFICADOR` | Territorio e Ingeniería PEX | Certificador PEX | `fija:opex:approve`, `fija:vr:assign` |
| `151` | `TERRITORIO_PEX_HFC_OPERACIONES` | Territorio e Ingeniería PEX | Operaciones HFC/FTTH | `fija:opex:approve`, `fija:vr:assign` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Soporte Especializado Zonal | `fija:opex:approve`, `fija:vr:assign` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Soporte Transversal Despliegue | `fija:opex:approve`, `fija:vr:assign` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Super-Usuario Operativo TI | `fija:admin:soporte`, `fija:opex:approve`, `fija:vr:assign` |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Empresas Colaboradoras (EECC):** Denegación absoluta (`SOD-FIJ-001`). Las contratas ejecutoras tienen prohibido interactuar con el botón `btnAbrirAsignarVR`, abrir modales de aprobación o auto-asignarse códigos de vales de reserva.
* **Perfiles Legados Deprecados:** Bloqueo total para perfiles como `ADMINISTRADOR` (`4`), `CAP` (`45`), `GESTOR VIP` (`10`) o `EECC` (`5`), mitigando riesgos de escalamiento de privilegios.

---

## 4. Diagrama de Navegación e Interacción Operativa

El siguiente diagrama detalla el flujo de interacción en dos pasos seguros implementado en la interfaz de usuario:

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

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

La interfaz adopta la nomenclatura formal estandarizada Java/.NET (`btn`, `mdl`, `txt`, `lbl`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `btnAbrirAsignarVR` | Botón Interactivo en Fila | Sí | Despliega el modal de captura, dispara `onClick`. | Ubicado en la celda superior de la columna ACCIÓN (icono de círculo verde con check blanco). Asocia el `idPlanObraPo` y el `itemplan` de la fila activa. |
| `mdlIngresoVR` | Ventana Modal Emergente | Sí | Contenedor primario de captura de VR. | Ventana con backdrop estático (`backdrop: static`, `keyboard: false`) para impedir el cierre involuntario al hacer clic fuera del recuadro. |
| `txtValeReserva` | Cuadro de Texto / Input | Sí | Entrada de datos para el Vale de Reserva. Eventos `onKeyPress`, `onInput`, `onBlur`. | Campo numérico reactivo. `Validators.compose([Validators.required, Validators.pattern('^[0-9]{7}$'), Validators.maxLength(7)])`. Intercepta teclas no numéricas impidiendo su tipado. |
| `btnContinuarVR` | Botón de Acción Principal | Sí | Ejecuta validación de formato y avanza al paso 2. Dispara `onClick`. | Evalúa la validez del formulario. Si el campo cumple los 7 dígitos numéricos, abre `mdlConfirmacionVR`. Si no cumple, detiene el flujo y activa `lblAlertaFormatoVR`. |
| `btnCancelarVR` | Botón de Acción Secundario | No | Descarta la captura. Dispara `onClick`. | Cierra la ventana `mdlIngresoVR`, resetea el control `txtValeReserva` y retorna el foco a la grilla principal sin modificar datos. |
| `lblAlertaFormatoVR` | Etiqueta / Texto Reactivo | No | Muestra advertencia de validación al usuario. | Etiqueta en tipografía roja con texto oficial `MSG-FIJ-602`: *"El vale de reserva debe tener 7 dígitos."*. Se oculta reactivamente cuando el campo adquiere la longitud válida. |
| `mdlConfirmacionVR` | Diálogo Modal de Confirmación | Sí | Segundo paso de doble confirmación visual. | Modal de alerta con mensaje centrado TO BE: *"¿Está seguro de asignar el vale de reserva?"* (`MSG-FIJ-CNF-001`). Corrige la leyenda anacrónica de "grafo". |
| `btnConfirmarVR` | Botón de Acción Positiva | Sí | Confirma la asignación y transfiere el control a `HU-FIJ-210`. Dispara `onClick`. | Botón rotulado como **"Si, Asignar VR"** (en AS-IS decía "Si, Asignar Grafo"). Invoca el servicio de mutación transaccional. |
| `btnDescartarConfirmacion` | Botón de Acción Negativa | No | Cancela el paso confirmatorio. Dispara `onClick`. | Rotulado como **"Cancelar"**. Cierra `mdlConfirmacionVR` y restaura el modal `mdlIngresoVR` conservando el valor digitado para su rectificación. |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad y Trazabilidad de Identificadores | El código de Vale de Reserva capturado queda anclado unívocamente al expediente de la orden y no puede reutilizarse ni mutarse fuera de los canales autorizados. | Integridad |
| `RN-GLO-002` | Autenticación y Autorización RBAC | La apertura del modal y la captura del VR solo procede bajo credenciales activas del Gestor TDP portador del Permiso DB 296 (`fija:opex:approve`, `fija:vr:assign`). | Bloqueante |
| `RN-FIJ-023` | Formato Estricto de Vale de Reserva de 7 Dígitos | El código ingresado debe satisfacer estrictamente la expresión regular `^[0-9]{7}$`. Se prohíben cadenas con menos o más de 7 dígitos, caracteres alfanuméricos, símbolos o espacios en blanco. | Bloqueante / Formato |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Contexto de Activación |
|---|---|:---:|---|
| `MSG-FIJ-601` | `"Su sesión ha expirado, ingrese nuevamente."` | Error | Token JWT vencido o sesión caducada al intentar interactuar con el modal. |
| `MSG-FIJ-602` | `"El vale de reserva debe tener 7 dígitos."` | Advertencia | Usuario ingresa una cadena numérica con longitud distinta de 7 e intenta continuar. |
| `MSG-FIJ-CNF-001` | `"¿Está seguro de asignar el vale de reserva?"` | Confirmación | Despliegue del diálogo modal confirmatorio TO BE (reemplaza a la leyenda anacrónica de grafo). |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-209 @gestion_vr @modal_vr @despliegue_fija
Característica: Modal de Captura y Validación de Formato de Vale de Reserva en Proyectos OPEX
  Como Gestor de Integratel (TDP) con Permiso DB 296 en la Bandeja de Aprobación OPEX (/liquiOpex)
  Quiero capturar y validar un Vale de Reserva con máscara estricta de 7 dígitos numéricos en dos pasos seguros
  Para asegurar la coherencia presupuestal y erradicar terminologías anacrónicas antes de la aprobación definitiva

  Antecedentes:
    Dado que el usuario ha iniciado sesión como Gestor TDP con roles autorizados y Permiso DB 296
    Y tiene cargada en pantalla la grilla de órdenes OPEX en la ruta canónica "/liquiOpex"
    Y existe una orden en estado "Pre-aprobado" con identificador "2026-030300015" vinculada al Itemplan "26-1351322590"

  @smoke @happy_path
  Escenario: Apertura de modal e ingreso conforme de Vale de Reserva de 7 dígitos
    Cuando el Gestor hace clic en el botón superior "btnAbrirAsignarVR" de la columna ACCIÓN
    Entonces el sistema despliega la ventana modal "mdlIngresoVR" con el título "Ingrese vale de reserva"
    Y el cursor se posiciona de forma automática en el campo "txtValeReserva"
    Y cuando el gestor ingresa la cadena numérica "6543210" y hace clic en el botón "btnContinuarVR"
    Entonces el sistema valida que la longitud y formato cumplan con la regla RN-FIJ-023
    Y oculta la ventana "mdlIngresoVR" y despliega el diálogo confirmatorio "mdlConfirmacionVR"
    Y el diálogo muestra la pregunta "¿Está seguro de asignar el vale de reserva?" junto al botón de acción "Si, Asignar VR".

  @negative @validation_length
  Escenario: Bloqueo de avance por ingreso de Vale de Reserva con longitud menor a 7 dígitos
    Dado que el Gestor se encuentra en la ventana modal "mdlIngresoVR"
    Cuando ingresa la cadena "12345" (5 dígitos) en el campo "txtValeReserva"
    Y hace clic en el botón "btnContinuarVR"
    Entonces el sistema impide la apertura del diálogo confirmatorio
    Y resalta el contorno del campo "txtValeReserva" en color de advertencia
    Y muestra la etiqueta reactiva "lblAlertaFormatoVR" con el mensaje MSG-FIJ-602: "El vale de reserva debe tener 7 dígitos."
    Y mantiene la ventana modal abierta permitiendo la rectificación de la entrada.

  @negative @validation_non_numeric
  Escenario: Intercepción de caracteres no numéricos durante la digitación
    Dado que el Gestor interactúa activamente con el campo "txtValeReserva"
    Cuando intenta tipear caracteres alfabéticos o caracteres especiales como "VR-7890"
    Entonces el interceptor reactivo onKeyPress rechaza las teclas no numéricas
    Y el campo "txtValeReserva" únicamente conserva y refleja los caracteres numéricos ingresados.

  @alternative @cancel_step1
  Escenario: Cancelación voluntaria del proceso en el modal de captura (Paso 1)
    Dado que el Gestor abrió la ventana modal "mdlIngresoVR" y digitó "1234567" en "txtValeReserva"
    Cuando hace clic en el botón "btnCancelarVR" ("CANCELAR")
    Entonces el sistema cierra la ventana modal sin emitir peticiones al servidor
    Y resetea el formulario a su estado inicial
    Y retorna el foco a la grilla principal sin alterar el estado de la orden.

  @alternative @cancel_step2
  Escenario: Descarte en el diálogo de confirmación y retorno al modal de captura (Paso 2)
    Dado que el Gestor completó la digitación válida y visualiza el diálogo "mdlConfirmacionVR"
    Cuando hace clic en el botón "btnDescartarConfirmacion" ("Cancelar")
    Entonces el sistema cierra el diálogo confirmatorio
    Y reabre la ventana modal "mdlIngresoVR"
    Y preserva la cadena previamente digitada en el control "txtValeReserva" para que el usuario pueda corregirla o continuar.
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

Las evidencias gráficas capturadas del aplicativo legado y homologadas para la arquitectura To-Be se encuentran almacenadas localmente:

### 9.1 Bandeja Principal y Columna de Acción
Ubicación del disparador modal (`btnAbrirAsignarVR`, botón superior con icono de círculo verde y check) en la grilla `/liquiOpex`:

![Bandeja de Aprobación OPEX](assets/Bandeja%20de%20Aprobación%20OPEX.png)

### 9.2 Modal de Captura y Alerta de Confirmación (AS-IS vs TO-BE)
Estructura del diálogo modal `mdlIngresoVR` con el campo de 7 dígitos y el texto de ayuda *"ejm: 0000000"*, junto a la alerta confirmatoria donde se aplica la corrección Poka-Yoke:

![Modal Aprobación](assets/Modal%20Aprobación.png)

### 9.3 Notificación de Advertencia por Formato Inválido
Despliegue del mensaje `MSG-FIJ-602` ante intentos de envío con longitud inferior o superior a 7 dígitos numéricos:

![Mensaje de Validación](assets/Mensaje%20de%20Validación.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
|:---:|:---:|---|---|
| `1.0.0` | 2026-11-30 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional basada en `HU-FIJ-209-input.md` y flujo `FL-FIJ-RT-LIQUIOPEX`. Formalización del patrón de 2 pasos seguros y erradicación del término "grafo" hacia "vale de reserva". |
