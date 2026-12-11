---
id: HU-FIJ-006
title: Gobernanza del Circuito de Firmas Digitales y Parametrización de Aprobación de Contratista
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Requerimiento y comportamiento funcional especificado por el negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definiciones o acuerdos de integración funcional pendientes por confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-006` ✅ **[Dato Entregado]**
- **Título de la Historia:** Gobernanza del Circuito de Firmas Digitales y Parametrización de Aprobación de Contratista ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** HubLean / Plan de Obras ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> Reportes -> Mantenimiento -> Subproyecto (Fija) -> Modal Tab 2: "Firmas del Sub-Proyecto" ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Configurar el circuito de suscripción electrónica del Acta de Certificación para el subproyecto, definiendo si se exige o se omite la firma del Jefe de la contrata (EECC) y asignando uno o varios usuarios autorizados para los niveles de Supervisión, Jefatura y Gerencia de Operaciones ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Adecuar los flujos de certificación según el modelo operativo del subproyecto y garantizar la redundancia de firmantes corporativos para agilizar la liquidación económica y pago de contratistas sin cuellos de botella ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el cierre formal de una obra de red fija se emite el Acta de Certificación. Por estándar general (`RN-FIJ-020`), el circuito contempla hasta 4 niveles de aprobación secuencial. Ciertos subproyectos no requieren la intervención de la contratista; en estos casos, la configuración permite omitir la firma de la EECC para iniciar directamente en la Supervisión interna. Asimismo, se configuran pools de usuarios autorizados por nivel para que cualquiera de los asignados pueda suscribir el acta.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario abre el modal de configuración de subproyecto y selecciona la pestaña **Tab 2: "Firmas del Sub-Proyecto"**.
- **Paso posterior en la operación (✅ Entregado):**  
  Al certificar una obra, el motor de firmas consulta esta parametrización para armar la secuencia de aprobación y notificar a los firmantes correspondientes.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - Si `Permite firma de jefe EECC` está marcado (`SÍ`): Circuito de 4 niveles (Jefe EECC -> Supervisor -> Jefe TDP -> Gerente).
  - Si `Permite firma de jefe EECC` está desmarcado (`NO`): Circuito optimizado de 3 niveles (Supervisor -> Jefe TDP -> Gerente).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Configuración del Tab 2: "Firmas del Sub-Proyecto"

| Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Reglas Funcionales | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Permite firma de jefe EECC** | Interruptor / Checkbox | **Sí** | - **SÍ:** La firma del Jefe de la contrata es el Nivel 1 obligatorio previo a la revisión interna.<br>- **NO:** Se omite a la contrata; el circuito inicia directamente en el Supervisor TDP (`RN-FIJ-024`). | ✅ **[Dato Entregado]** |
| **SUPERVISOR** | Selector Múltiple de Usuarios | **Sí** | Lista de usuarios con perfil Supervisor de Obra. Permite asignar múltiples supervisores habilitados para firmar. | ✅ **[Dato Entregado]** |
| **JEFE TDP** | Selector Múltiple de Usuarios | **Sí** | Lista de usuarios con perfil Jefatura TDP. Permite asignar múltiples jefes habilitados para firmar. | ✅ **[Dato Entregado]** |
| **GERENTE** | Selector Múltiple de Usuarios | **Sí** | Lista de usuarios con perfil Gerencia de Operaciones. Permite asignar múltiples gerentes habilitados para firmar. | ✅ **[Dato Entregado]** |

### 3.2 Secuencia Jerárquica Dinámica de Aprobación

| Nivel de Firma | Rol Responsable | Condición de Activación | Comportamiento Funcional | Estado / Auditoría |
| :---: | :--- | :--- | :--- | :--- |
| **Nivel 1** | Jefe EECC (Contratista) | Solo si `Permite firma de jefe EECC = SÍ` | Conformidad técnica de liquidación por parte de la empresa colaboradora. | ✅ **[Dato Entregado]** |
| **Nivel 2** | Supervisor TDP | Siempre activo | Conformidad técnica y validación de metrados por parte de la supervisión interna. | ✅ **[Dato Entregado]** |
| **Nivel 3** | Jefe de Departamento TDP | Siempre activo (tras Nivel 2) | Autorización presupuestaria y visto bueno de jefatura. | ✅ **[Dato Entregado]** |
| **Nivel 4** | Gerente de Operaciones TDP | Siempre activo (tras Nivel 3) | Aprobación corporativa final que autoriza el cierre económico de la obra. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios administradores o gestores autorizados pueden configurar el circuito de firmas. | ✅ **[Dato Entregado]** |
| **`RN-GLO-005`** | **Circuito Universal Jerárquico de Firmas Digitales** | Rige el estándar transversal de 4 niveles secuenciales para el cierre formal de actas. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-020`** | **Circuito Universal Jerárquico de Firmas Digitales (Fija)** | Cumplimiento estricto del orden secuencial en red fija. Ningún nivel superior puede firmar si el nivel previo no ha completado su suscripción. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-024`** | **Condicionamiento y Exclusión Dinámica de Firma Jefe EECC** | Si el subproyecto no requiere intervención de la contrata, el flujo excluye el Nivel 1 y arranca en Supervisión interna. | ✅ **[Dato Entregado]** |

---

## 5. Mensajería del Sistema

- **Mensaje Informativo (Exclusión de Firma EECC):** `MSG-FIJ-024`  
  *Texto oficial:* `"Configuración de firmas actualizada: Se omite la firma de Jefe EECC para este subproyecto en el Acta de Certificación."`
- **Mensaje de Error (Firmantes Obligatorios Incompletos):** `MSG-FIJ-ERR-007`  
  *Texto oficial:* `"Debe asignar al menos un usuario firmante para cada nivel corporativo obligatorio (Supervisor, Jefe y Gerente)."`

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Ruta de Evidencias:** `04_borradores/HU-FIJ-006/assets/`
- **Descripción de Pantalla:** Pestaña Tab 2 con interruptor superior destacado y 3 selectores de usuarios con soporte de chips múltiples.
- **Auditoría de Brechas:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Definir si la sustitución temporal de firmantes por vacaciones debe gestionarse por subproyecto o de forma centralizada en el módulo de usuarios.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_subproyectos_fija
Característica: Circuito de Firmas Digitales y Padrón de Firmantes en Subproyectos Fija

  @happy_path
  Escenario: Configuración completa de firmantes internos obligatorios
    Dado que el gestor configura el circuito de firmas en el Tab 2 "Firmas"
    Cuando asigna los usuarios para Supervisor TDP, Jefe TDP y Gerente
    Y guarda los cambios
    Entonces el sistema persiste la matriz de firmantes para las actas del subproyecto

  @validation @negative
  Escenario: Bloqueo de guardado por omisión de firmante obligatorio
    Dado que el gestor omite seleccionar el usuario Gerente en la matriz de firmas
    Cuando intenta guardar la configuración
    Entonces el sistema rechaza el guardado emitiendo el mensaje de error MSG-FIJ-ERR-007
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 155 (`HU-FIJ-006`)
- **Jira / Requerimiento:** `REQ-FIJ-006 / HU-FIJ-006`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_subproyectos.md`
