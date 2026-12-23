---
id: HU-USR-002
title: "Especificación Funcional: Gestión Segura de Credenciales, Modal Cambio de Contraseña y Atajo DNI"
domain: usuarios
status: Obsoleto
replaced_by: HU-USR-006
last_updated: 2026-12-11
---

# [OBSOLETO] HU-USR-002 -- Especificación Funcional: Gestión Segura de Credenciales, Modal Cambio de Contraseña y Atajo DNI

> **⚠️ AVISO DE OBSOLESCENCIA (2026-12-11):** Historia **OBSOLETA / REEMPLAZADA** por la arquitectura Target de **Amazon Cognito federado con Microsoft Entra ID (Active Directory)** y el flujo de alta JIT definido en `HU-USR-006`. No implementar.

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `usuarios` (Seguridad y Gestión de Credenciales)  
> **Módulo:** Seguridad / Credenciales (`HL-134`)  
> **Estado:** Listo para Refinamiento y Planificación de Sprint (DoR Cumplido)  
> **Última Actualización:** 2026-09-17  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y matriz de controles de pantalla](#22-solución-funcional-y-matriz-de-controles-de-pantalla)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Administrador de Seguridad / Gestor Integratel  
**Quiero** Restablecer o actualizar la contraseña de un usuario mediante un diálogo modal seguro, disponiendo de la opción de reseteo rápido asignando el número de documento como contraseña temporal de expiración forzada y despachando una notificación inmediata por correo al titular  
**Para** Cumplir con las directivas corporativas de ciberseguridad (CoE Seguridad), prevenir contraseñas débiles y garantizar que toda credencial temporal deba ser sustituida obligatoriamente en el primer inicio de sesión del usuario.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En el día a día operativo, usuarios de contratistas externas y colaboradores internos sufren bloqueos de cuenta, olvidos de credenciales o requieren rotaciones periódicas de claves.

Para asegurar una operación ágil sin vulnerar la seguridad:
1. El Administrador puede abrir el modal *"Cambiar Contraseña"* directamente desde la fila del usuario en la grilla principal (`HU-USR-001`).
2. El modal provee un verificador de robustez en tiempo real que asegura el cumplimiento de las políticas de longitud, mayúsculas, minúsculas, dígitos y caracteres especiales.
3. Se incorpora el botón de atajo *"Establecer como DNI"*, el cual preconfigura el número de documento como contraseña provisoria y programa el sistema para que, al momento del siguiente login del usuario, se le exija obligatoriamente definir una contraseña definitiva antes de ingresar.
4. Tras confirmarse el cambio, se notifica inmediatamente por correo electrónico a la casilla corporativa del colaborador informando el reseteo con fecha, hora y origen.

---

### 2.2 Solución funcional y matriz de controles de pantalla

#### Modal: "CAMBIAR CONTRASEÑA"
| Control / Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Identificación de Usuario** | Cabecera informativa | Informativo | Muestra el nombre completo, username y DNI del colaborador objetivo. |
| **Nueva Contraseña** | Input Password con visor | **Sí** | Permite ingresar la nueva clave. Incluye icono de ojo para alternar visibilidad. Validación reactiva de robustez con checklist interactivo. |
| **Repetir Contraseña** | Input Password con visor | **Sí** | Debe coincidir exactamente con el campo anterior. Alerta en tiempo real si existe discrepancia. |
| **Indicador de Robustez** | Barra visual de progreso | Informativo | Semáforo: Débil (rojo), Media (ámbar), Fuerte (verde) según el cumplimiento de requisitos. |
| **Botón "Establecer como DNI"** | Botón de acción secundaria | No | Rellena automáticamente ambos campos con el DNI del usuario, activa la advertencia de forzado de cambio y habilita el guardado. |
| **Botón "Aceptar"** | Botón Primario (Submit) | **Sí** | Deshabilitado hasta que las contraseñas coincidan y cumplan la política. Al pulsar, solicita confirmación (`MSG-CNF-002`). |
| **Botón "Cancelar"** | Botón Secundario | No | Cierra el diálogo sin aplicar modificaciones. |

---

### 2.3 Delimitación estricta de alcance

> 🚫 **FUERA DE ALCANCE PARA ESTA HISTORIA:**  
> - El flujo de pantalla donde el usuario final inicia sesión y es forzado a cambiar su contraseña temporal corresponde a la interfaz de Login / Recuperación de Autoservicio.
> - La modificación de nombres, correo o contrata pertenece a `HU-USR-003`.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código Regla | Nombre de la Regla | Tipo / Severidad | Comportamiento Funcional | Mensaje Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Permiso de Seguridad** | **Bloqueante** | Solo usuarios autenticados con rol de administración de seguridad pueden resetear claves de terceros. | `MSG-ERR-001` |
| **`RN-USR-002`** | **Complejidad y Notificación CoE** | **Validación** | Mínimo 8 y máx. 64 caracteres, mayúscula, minúscula, número y especial (`@$!%*?&#._-`). Envío automático de notificación por correo al titular. | `MSG-ERR-004` / `MSG-SUC-002` |
| **`RN-USR-003`** | **Atajo DNI y Forzado de Cambio** | **Transición** | Asignar DNI como clave temporal marca la cuenta para forzar la actualización inmediata en el próximo login. | `MSG-WRN-001` |
| **`RN-USR-010`** | **Coincidencia de Contraseñas** | **Validación** | Ambos campos de clave deben ser estrictamente idénticos para habilitar la confirmación. | `MSG-ERR-003` |

### Catálogo Oficial de Mensajes
* **`MSG-SUC-002`:** *"La contraseña del usuario {username} ha sido actualizada exitosamente. Se ha enviado un correo de notificación."* (Toast verde).
* **`MSG-WRN-001`:** *"Ha seleccionado establecer el DNI como contraseña temporal. El usuario será obligado a cambiarla en su próximo inicio de sesión. ¿Desea continuar?"* (Alerta modal).
* **`MSG-CNF-002`:** *"¿Confirma la actualización de credenciales para el usuario {username}?"* (Modal de confirmación final).
* **`MSG-ERR-003`:** *"Las contraseñas ingresadas no coinciden. Por favor verifique."* (Texto de error inline rojo).
* **`MSG-ERR-004`:** *"La contraseña no cumple con la política de seguridad (mínimo 8 caracteres, mayúscula, minúscula, número y carácter especial)."* (Banner de advertencia).

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    A(["🟢 Inicio: Administrador pulsa 'Cambiar Contraseña'"]) --> B["Abre modal 'Cambiar Contraseña' con datos del usuario"]
    B --> C{"Opción elegida"}
    
    C -- "Ingreso Manual" --> D["Digita Nueva Contraseña y Confirmación"]
    D --> E{"¿Cumple complejidad y coincidencia?"}
    E -- "No" --> F["Muestra error MSG-ERR-003 o MSG-ERR-004"]
    F --> D
    E -- "Sí" --> G["Habilita botón Aceptar"]
    
    C -- "Atajo DNI" --> H["Presiona 'Establecer como DNI'"]
    H --> I["Sistema autocompleta con DNI y muestra MSG-WRN-001"]
    I --> J["Marca cambio forzado obligatorio en próximo login"]
    J --> G
    
    G --> K["Presiona Aceptar y confirma en MSG-CNF-002"]
    K --> L["Actualiza credencial con cifrado de seguridad"]
    L --> M["Despacha correo de notificación al usuario"]
    M --> N["Muestra toast de éxito MSG-SUC-002 y cierra modal"]
    N --> O(["🔴 Fin: Contraseña restablecida exitosamente"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

* **Ventana Emergente Centrada:** Diálogo estilizado con cabecera en morado suave, indicando *"Gestión de Credenciales: Juan López (jlopez_cobra) - DNI 41258963"*.
* **Campos con Icono Ojo:** Inputs modernos con botón flotante para revelar u ocultar la clave.
* **Checklist de Robustez Reactivo:**
  - [x] Al menos 8 caracteres
  - [x] Al menos 1 mayúscula (A-Z)
  - [x] Al menos 1 minúscula (a-z)
  - [x] Al menos 1 número (0-9)
  - [x] Al menos 1 carácter especial
* **Botón Destacado "Establecer como DNI":** Botón delineado con icono de credencial para reseteo en 1 clic.

---

## 6. Posibles Escenarios Operativos

1. **Reseteo Rápido en Mesa de Ayuda:** Un técnico en campo llama a la central porque bloqueó su cuenta; el gestor ubica su DNI, pulsa *"Establecer como DNI"*, confirma el modal y el técnico puede entrar inmediatamente con su DNI para cambiarla.
2. **Definición de Clave Manual Asistida:** El administrador define una contraseña robusta dictada bajo protocolo seguro y el sistema confirma el éxito enviando el log de auditoría al correo del usuario.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
# language: es
@dominio_usuarios @seguridad @HU-USR-002
Característica: Gestión Segura de Credenciales y Reseteo con Atajo DNI

  @smoke @happy_path
  Escenario: Reseteo exitoso asignando DNI como contraseña temporal
    Dado que el administrador abre el modal de cambio de contraseña para "calvarado" con DNI "45879632"
    Cuando presiona el botón "Establecer como DNI"
    And confirma la advertencia "MSG-WRN-001" y la confirmación "MSG-CNF-002"
    Entonces el sistema actualiza la contraseña temporalmente
    And activa el forzado de cambio de clave en el próximo inicio de sesión
    And despacha una notificación por correo al usuario
    And presenta el mensaje de éxito "MSG-SUC-002"

  @negative @validation
  Escenario: Bloqueo de guardado por contraseña que no cumple complejidad
    Dado que el modal de cambio de contraseña está abierto
    Cuando el administrador escribe "abc123" en ambos campos de contraseña
    Then el sistema resalta los requisitos faltantes en el checklist visual
    And muestra el mensaje de error "MSG-ERR-004"
    And el botón "Aceptar" permanece inactivo

  @negative @validation
  Escenario: Bloqueo de guardado por discrepancia entre contraseñas
    Dado que el modal de cambio de contraseña está abierto
    When ingresa "ClaveSegura@2026" en nueva contraseña y "ClaveSegura@2025" en repetir contraseña
    Then el sistema muestra la advertencia inline "MSG-ERR-003"
    And no permite confirmar el envío
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Referencia As-Is:** Diálogo legacy capturado en `assets/modal_cambio_password.png`.
* **Mejoras To-Be:** Indicador reactivo de fortaleza de contraseña, prevención de ataques de fuerza bruta y notificación asíncrona inmediata por correo corporativo.

---

## 9. Dependencias Funcionales

* **Prerrequisito:** `HU-USR-001` (Bandeja DataTable de Usuarios).
* **Historias Relacionadas:** `HU-USR-003` (Identidad de Usuario).

---

## 10. Quality Gates (DoR / DoD Funcional)

* **DoR:** Reglas `RN-USR-002` y `RN-USR-003` catalogadas en SSOT, matriz de controles definida y Gherkin revisado.
* **DoD:** Modal funcional en Angular 17+ con validaciones reactivas, notificación enviada y aprobación de QA.
