---
id: HU-USR-002
title: Gestión Segura de Credenciales, Modal Cambio de Contraseña, Atajo DNI con Expiración Forzada y Notificación CoE
epic: Mantenimiento de Maestros
domain: usuarios
bounded_context: seguridad
shared_dependencies:
  - administracion_usuarios
  - notificaciones
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-002
  - RN-USR-002
  - RN-USR-003
status: Obsoleto
replaced_by: HU-USR-006
priority: N/A
---

# [OBSOLETO] Ficha de Levantamiento: HU-USR-002

> **Estado del Documento:** **OBSOLETO / REEMPLAZADO** (2026-12-11)  
> **Motivo:** La gestión de contraseñas locales (BCrypt, atajo DNI y expiración forzada) queda **descartada** en la arquitectura Target GESOSIS. Toda autenticación y gestión de credenciales se delega a **Amazon Cognito federado con Microsoft Entra ID (Active Directory)** y el alta JIT descrita en `HU-USR-006`.  
> **Referencia:** `../HU-USR-006/HU-USR-006-input.md`

---

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `usuarios` (Seguridad y Gestión de Credenciales)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información funcional confirmada por el requerimiento de negocio y directivas de seguridad.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Integración con servicios IAM institucionales / Azure AD / AWS Cognito.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-002`
- **Título de la Historia:** Gestión Segura de Credenciales, Modal Cambio de Contraseña, Atajo DNI con Expiración Forzada y Notificación CoE
- **Sistema Origen (Legacy):** HubLean / Mantenimiento de Usuarios (`HL-134`)
- **Módulo Funcional:** Seguridad / Gestión de Credenciales
- **Rol de Usuario (Como):** Administrador de Seguridad / Gestor Integratel
- **Acción / Necesidad (Quiero):** Restablecer o actualizar la contraseña de un usuario mediante un modal seguro, con opción de reseteo rápido asignando el DNI como clave temporal de expiración forzada y notificación inmediata al buzón del usuario.
- **Valor / Beneficio (Para):** Cumplir con los estándares de ciberseguridad corporativos (CoE Seguridad), evitar el uso de claves débiles y asegurar que las contraseñas temporales sean reemplazadas obligatoriamente en el primer ingreso.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Los administradores frecuentemente atienden solicitudes de reseteo de claves de operadores de contratas y gestores de obra. El sistema debe agilizar este procedimiento sin degradar los controles criptográficos ni omitir la trazabilidad de accesos.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador localiza al usuario en la bandeja principal (`HU-USR-001`) y pulsa el botón *"Cambiar Contraseña"* (Icono de Llave / Candado).
- **Paso posterior en la operación (✅ Entregado):**  
  Al guardar la nueva clave, el sistema despacha una notificación asíncrona por correo electrónico y, si se aplicó el atajo DNI, el usuario será interceptado en su siguiente login para forzar el cambio.
- **Premisa de Estado Operativo:**  
  Solo se puede cambiar la clave a usuarios que no se encuentren en estado `DESACTIVADO_DEFINITIVO`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Modal "Cambiar Contraseña"

| Campo / Control | Tipo de Control | ¿Obligatorio? | Comportamiento y Validaciones | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **NUEVA CONTRASEÑA** | Input Password | **Sí** | Oculta caracteres por defecto con botón "Ver/Ocultar" (ojo). Ejecuta `trim()` automático. Valida complejidad en tiempo real: mín. 8 caracteres, 1 mayúscula, 1 minúscula, 1 número y 1 especial (`@$!%*?&#._-`). | ✅ Dato entregado. |
| **REPETIR CONTRASEÑA** | Input Password | **Sí** | Oculta caracteres por defecto. Validación reactiva de coincidencia idéntica con el campo anterior. Muestra mensaje de discrepancia si difieren. | ✅ Dato entregado. |
| **Botón "ESTABLECER COMO DNI"** | Botón Secundario | No | Acción rápida que autocompleta ambos campos con el número de documento de identidad del usuario. Activa el flag transaccional `mustChangePassword = true` y despliega alerta preventiva. | ✅ Dato entregado. |
| **Botón "ACEPTAR"** | Botón Primario (Submit) | **Sí** | Habilitado únicamente cuando ambos campos coinciden y cumplen las políticas de complejidad. Envía la petición con payload cifrado al microservicio. | ✅ Dato entregado. |
| **Botón "CANCELAR"** | Botón Secundario | No | Cierra el modal sin persistir cambios y limpia los inputs en memoria. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | Solo administradores con scope de seguridad pueden resetear credenciales de terceros. | ✅ Validado. |
| **`RN-USR-002`** | **Complejidad y Notificación CoE** | Validación regex estricta de robustez de contraseña y despacho de correo asíncrono con timestamp e IP. | ✅ Validado. |
| **`RN-USR-003`** | **Atajo DNI con Expiración Forzada** | Asignación temporal de documento como clave activa bandera `mustChangePassword = true`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-002`  
  *Texto oficial:* *"La contraseña del usuario {username} ha sido actualizada exitosamente. Se ha enviado un correo de notificación."*
- **Mensaje de Advertencia (Modal DNI):** `MSG-WRN-001`  
  *Texto oficial:* *"Ha seleccionado establecer el DNI como contraseña temporal. El usuario será obligado a cambiarla en su próximo inicio de sesión. ¿Desea continuar?"*
- **Mensaje de Confirmación:** `MSG-CNF-002`  
  *Texto oficial:* *"¿Confirma la actualización de credenciales para el usuario {username}?"*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-003`: *"Las contraseñas ingresadas no coinciden. Por favor verifique."*
  - `MSG-ERR-004`: *"La contraseña no cumple con la política de seguridad requerida (mínimo 8 caracteres, mayúscula, minúscula, número y carácter especial)."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal Legacy de Cambio de Contraseña
* **Archivo local:** `assets/modal_cambio_password.png`
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):** Diálogo emergente con campos de clave, confirmación, atajo a DNI y validación de coincidencia.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios
Característica: Gestión de Credenciales, Restablecimiento de Contraseña y Atajo DNI

  @smoke @happy_path
  Escenario: Restablecimiento de clave a contraseña temporal basada en DNI
    Dado que un administrador edita las credenciales del usuario "jgarcia"
    Cuando presiona la opción "Asignar DNI como Contraseña Temporal"
    Y confirma en el diálogo MSG-CNF-003
    Entonces el sistema actualiza la clave y exige cambio obligatorio en el siguiente inicio de sesión

  @validation @negative
  Escenario: Rechazo de clave por incumplimiento de política de complejidad
    Dado el modal de cambio de contraseña abierto
    Cuando el administrador ingresa una clave débil que no cumple los requisitos de seguridad
    Entonces el sistema detiene el guardado emitiendo la alerta de error MSG-ERR-004
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 161 (`HL-134` / `HU-USR-002`)
- **Jira / Requerimiento:** `REQ-IAM-002 / HU-USR-002`
- **Lineamientos CoE:** `02_contexto/lineamientos_coe/CoE Seguridad.md`
