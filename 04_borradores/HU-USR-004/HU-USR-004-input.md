---
id: HU-USR-004
title: "Parametrización Fija: Perfiles Múltiples, Validación Presupuestal Multinivel (Proyecto x Jefatura x Nivel) y Firma de Subproyectos"
epic: Mantenimiento de Maestros
domain: usuarios
bounded_context: administracion_usuarios
shared_dependencies:
  - fija
  - seguridad
  - firmas_digitales
prerequisites:
  - HU-USR-001
  - HU-USR-003
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-USR-006
  - RN-USR-007
  - RN-USR-008
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `usuarios` (Configuración y Parametrización para Red Fija)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Especificación funcional completa de perfiles, matriz presupuestal y roles de firma institucional.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Sincronización automática de scopes JWT al actualizar asignaciones en tiempo de ejecución.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-004`
- **Título de la Historia:** Parametrización Fija: Perfiles Múltiples, Validación Presupuestal Multinivel (Proyecto x Jefatura x Nivel) y Firma de Subproyectos
- **Sistema Origen (Legacy):** HubLean / Mantenimiento de Usuarios (`HL-134`)
- **Módulo Funcional:** Registro y Gestión de Usuarios / Configuración Fija
- **Rol de Usuario (Como):** Administrador de Seguridad / Gestor Integratel
- **Acción / Necesidad (Quiero):** Parametrizar los perfiles de acceso para la red fija, configurar la matriz de validación presupuestal escalonada (Proyecto x Jefatura x Nivel) y designar los roles institucionales y subproyectos habilitados para la firma digital de actas.
- **Valor / Beneficio (Para):** Establecer un control granular de autorizaciones sobre el gasto en obras de red fija y asegurar el cumplimiento jerárquico de las firmas de liquidación de proyectos.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Las obras de red fija abarcan múltiples jefaturas territoriales y tipologías de inversión (Capex/Opex). Un gestor puede estar facultado para aprobar presupuestos en ciertas regiones y en determinados proyectos, mientras que otros usuarios actúan exclusivamente como firmantes técnicos.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador tiene abierta la ficha de edición del usuario (`HU-USR-003`) y selecciona la pestaña *"Configuración Fija"*.
- **Paso posterior en la operación (✅ Entregado):**  
  Al guardar los parámetros, el backend actualiza la matriz de autorizaciones y los tokens de sesión reflejan los nuevos permisos al consultar o aprobar obras en el dominio Fija.
- **Premisa de Estado Operativo:**  
  La asignación de roles de firma de contrata (`Rol 3: Jefe EECC`) está condicionada a la EECC única configurada en los datos generales (`RN-USR-006`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pestaña de Configuración: Dominio FIJA

| Bloque / Parámetro | Tipo de Control | ¿Obligatorio? | Opciones y Comportamiento Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Perfiles Fija** | Multi-select con tags | No | Catálogo de perfiles operativos del dominio Fija (ej: `Consulta Fija`, `Planificador Fija`, `Gestor Obras Fija`, `Validador Liquidación`). Permite selección múltiple sin límite. Aplica validación anti-duplicados. | ✅ Dato entregado. |
| **Validación Presupuestal: Proyectos** | Multi-select con buscador | No | Catálogo de proyectos activos del dominio Fija (ej: `FTTH`, `HFC`, `TRANSPORTE`, `EMERGENCIAS`, `PLANTA EXTERNA`). Permite selección múltiple. | ✅ Dato entregado. |
| **Validación Presupuestal: Jefaturas** | Multi-select con buscador | No | Catálogo de las **17 Jefaturas Territoriales** del país: `Arequipa`, `Ayacucho`, `Cajamarca`, `Chiclayo`, `Chimbote`, `Cusco`, `Huancayo`, `Ica`, `Iquitos`, `Piura`, `Puno`, `Tacna`, `Trujillo`, `Lima Centro`, `Lima Este`, `Lima Norte`, `Lima Sur`. Permite opción "Seleccionar Todas". | ✅ Dato entregado. |
| **Validación Presupuestal: Nivel** | Multi-select | No | Valores cerrados: `Ninguno`, `Nivel 1` (Revisión y validación inicial), `Nivel 2` (Aprobación final de gasto). | ✅ Dato entregado. |
| **Rol de Firma (Fija)** | Multi-select | No | Roles institucionales para suscripción de actas de certificación: `Rol 1 (Gerente)`, `Rol 2 (Jefe TDP)`, `Rol 3 (Jefe EECC)`, `Rol 4 (Supervisor)`. | ✅ Dato entregado. |
| **Subproyectos a Firmar** | Multi-select con buscador | No | Catálogo de subproyectos activos de la Fija asignados para visar y estampar firma digital en actas. | ✅ Dato entregado. |
| **Botón GUARDAR CONFIGURACIÓN FIJA** | Botón Primario | **Sí** | Persiste la matriz relacional de validación presupuestal y asignaciones de firma en el repositorio central. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | Solo administradores pueden alterar perfiles y parámetros de firma. | ✅ Validado. |
| **`RN-GLO-005`** | **Circuito Jerárquico de Firmas** | Los roles de firma asignados deben respetar la jerarquía Nivel 1 a 4. | ✅ Validado. |
| **`RN-USR-006`** | **Unicidad de EECC** | Los roles de firma para EECC quedan circunscritos a la contrata asignada. | ✅ Validado. |
| **`RN-USR-007`** | **Validación Presupuestal Escalonada** | Control multidimensional por Proyecto x Jefatura x Nivel de Validación. | ✅ Validado. |
| **`RN-USR-008`** | **Parametrización de Firmas Fija** | Asignación nominal de roles y subproyectos para estampación de rúbrica. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-004`  
  *Texto oficial:* *"La parametrización del dominio Fija para el usuario {username} ha sido guardada exitosamente."*
- **Mensaje de Confirmación:** `MSG-CNF-004`  
  *Texto oficial:* *"¿Confirma la asignación de permisos y niveles presupuestales para el dominio Fija en el usuario {username}?"*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-009`: *"Debe seleccionar al menos un proyecto o jefatura si ha definido un Nivel de Validación Presupuestal mayor a Ninguno."*
  - `MSG-ERR-010`: *"El rol de firma seleccionado requiere la asignación de al menos un subproyecto."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario Legacy de Configuración Fija
* **Archivo local:** `assets/configuracion_fija_usuario.png`
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):** Pestaña con selectores múltiples para perfiles, matriz de jefaturas y proyectos para aprobación de presupuesto, y bloque de asignación de roles de firma digital.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios
Característica: Configuración de Dominio Fija, Scopes JWT, Permisos RBAC y Roles de Firma

  @smoke @happy_path
  Escenario: Asignación exitosa de perfiles y roles de firma en dominio Fija
    Dado que el administrador configura los permisos de Fija para un usuario
    Cuando asigna los perfiles de "GESTOR DE OBRA" y rol de firma "SUPERVISOR TDP"
    Y guarda los cambios
    Entonces el sistema inyecta los Scopes JWT correspondientes y confirma con MSG-SUC-004

  @validation @negative
  Escenario: Rechazo de rol de firma sin asignación de subproyectos
    Dado que el administrador asigna un rol de firma obligatorio
    Cuando omite vincular al menos un subproyecto elegible
    Entonces el sistema bloquea el guardado emitiendo la alerta MSG-ERR-010
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 163 (`HL-134` / `HU-USR-004`)
- **Jira / Requerimiento:** `REQ-IAM-004 / HU-USR-004`
