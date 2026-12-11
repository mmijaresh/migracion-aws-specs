---
id: HU-MAS-007
title: "Especificación Funcional: Opciones Adicionales Móvil – PEP 2, Posición 1 y Sin Contrato"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-007 -- Especificación Funcional: Opciones Adicionales Móvil

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** Modal Configuración → Tab 3 "Opciones Adicionales" + Botón Guardar Global  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`)  
**Quiero** Parametrizar las configuraciones avanzadas del subproyecto: correlativo base PEP 2 (inicio en `001`), forzar posición fija de ítem `1` (PO = 1) y marcar la opción Sin Contrato cuando aplique  
**Para** Asegurar compatibilidad contable con SAP WBS/PEP, permitir OC con estructura fija y habilitar obras que operen sin vinculación contractual obligatoria.

---

## 2. Descripción del Requerimiento

### 2.1 Campos del Tab 3: "Opciones Adicionales"

| Campo | Tipo | Obligatorio | Valor por Defecto | Comportamiento |
| :--- | :--- | :---: | :---: | :--- |
| **CORRELATIVO PARA PEP 2** | Input texto/numérico | Sí | `001` | Define el correlativo base de la estructura WBS/PEP 2 en SAP. Formato: 3 dígitos numéricos con cero relleno. |
| **POSICIÓN DEL ÍTEM (PO = 1)** | Switch / Checkbox | No | Desmarcado | Al activarse, fija invariablemente la posición del ítem en `1` para todas las solicitudes de compra SAP de este subproyecto. |
| **SIN CONTRATO** | Switch / Checkbox | No | Desmarcado | Al activarse, exime la obligatoriedad de asociar un contrato marco a las obras del subproyecto. **Distinto de la exención de firma EECC (→ HU-MAS-006).** |
| **Botón GUARDAR GLOBAL** | Botón primario | Sí | — | Valida y persiste las 3 pestañas (Tab 1 + Tab 2 + Tab 3) en una única transacción atómica. |

### 2.2 Nota de Alcance Diferido
> **Alcance Diferido / Pendiente de Activación:** El mantenimiento de proyectos macro de Más Despliegue (Tabs Proyecto y Firmas EECC a nivel de proyecto macro) queda formalmente fuera de este ciclo de entrega.

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría de Opciones | Todo cambio en opciones adicionales se registra en historial delta |
| `RN-MAS-016` | Posición Fija PO = 1 | Si activo, todas las POs del subproyecto fijan posición en ordinal `1` |
| `RN-MAS-017` | Correlativo PEP 2 | Correlativo base inicializado en `001`; formato de 3 dígitos numéricos estricto |

---

## 4. Flujo Operativo (Guardado Global Modal)

```mermaid
flowchart TD
    Start(["🟢 Admin completa Tab 3 Opciones Adicionales"]) --> FillPep2["Ingresa Correlativo PEP 2 (001 por defecto)"]
    FillPep2 --> TogglePO{"¿Activa Posición Fija PO=1?"}
    TogglePO -- "Sí" --> Po1Active["Todas las POs del subproyecto fijan posición en 1 (RN-MAS-016)"]
    TogglePO -- "No" --> Po1Inactive["Posición calculada normalmente"]
    Po1Active --> ToggleSC
    Po1Inactive --> ToggleSC
    ToggleSC{"¿Activa Sin Contrato?"} -- "Sí" --> SinContratoFlow["Obras del subproyecto no requieren contrato marco"]
    ToggleSC -- "No" --> ConContratoFlow["Obras exigen contrato marco (estándar)"]
    SinContratoFlow --> ClickSave["Presiona 'Guardar' global del modal"]
    ConContratoFlow --> ClickSave
    ClickSave --> ValidateAll{"¿Tab 1, Tab 2 y Tab 3 válidos?"}
    ValidateAll -- "No" --> ShowErrors["Señala pestaña con errores"]
    ShowErrors --> Start
    ValidateAll -- "Sí" --> ValidatePep2{"¿Formato PEP 2 correcto (3 dígitos)?"}
    ValidatePep2 -- "No" --> ShowPep2Error["MSG-MAS-ERR-011: formato inválido"]
    ShowPep2Error --> FillPep2
    ValidatePep2 -- "Sí" --> Persist["Persiste Tabs 1+2+3 en transacción atómica"]
    Persist --> Success["MSG-MAS-SUC-005: configuración guardada exitosamente"]
    Success --> End(["🔴 Grilla actualizada con la nueva configuración"])
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-MAS-007 @happy_path
Escenario: Guardado global exitoso del modal de configuración
  Dado que el usuario completa Tab 1, Tab 2 y Tab 3 correctamente
  Cuando presiona el botón "Guardar" global del modal
  Entonces el sistema persiste las tres secciones en una única transacción
  Y emite el mensaje MSG-MAS-SUC-005

@HU-MAS-007 @happy_path
Escenario: Posición de ítem forzada en solicitud de compra SAP
  Dado que "Posición del Ítem (PO = 1)" está activo en el subproyecto
  Cuando se emite una solicitud de compra para una obra de este subproyecto
  Entonces el sistema fija automáticamente la posición en el valor ordinal 1

@HU-MAS-007 @validation
Escenario: Bloqueo por formato inválido del correlativo PEP 2
  Dado que el usuario ingresa "AB1" en el campo "Correlativo para PEP 2"
  Entonces el sistema rechaza el guardado con MSG-MAS-ERR-011
```
