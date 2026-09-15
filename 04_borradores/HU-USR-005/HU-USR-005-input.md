---
id: HU-USR-005
title: "Parametrización Más Despliegue: Perfiles de Transporte/Móvil, Asignación de Proyectos/Subproyectos a Firmar y Gobernanza EECC"
epic: Mantenimiento de Maestros
domain: usuarios
bounded_context: administracion_usuarios
shared_dependencies:
  - mas_despliegue
  - seguridad
  - firmas_digitales
prerequisites:
  - HU-USR-001
  - HU-USR-003
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-USR-006
  - RN-USR-008
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `usuarios` (Configuración y Parametrización para Más Despliegue / Red Móvil y Transporte)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Especificación funcional de perfiles operativos de transporte/móvil y asignación de proyectos/subproyectos a firmar.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Sincronización de eventos Kafka para propagación de cambios a microservicios satélites de Más Despliegue.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-005`
- **Título de la Historia:** Parametrización Más Despliegue: Perfiles de Transporte/Móvil, Asignación de Proyectos/Subproyectos a Firmar y Gobernanza EECC
- **Sistema Origen (Legacy):** HubLean / Mantenimiento de Usuarios (`HL-134`)
- **Módulo Funcional:** Registro y Gestión de Usuarios / Configuración Más Despliegue
- **Rol de Usuario (Como):** Administrador de Seguridad / Gestor Integratel
- **Acción / Necesidad (Quiero):** Configurar los perfiles de acceso para las operaciones de Más Despliegue (Transporte FO, Red Móvil Celular, Adecuaciones) y asignar los roles institucionales junto con los proyectos y subproyectos específicos autorizados para la firma digital de actas.
- **Valor / Beneficio (Para):** Delimitar las capacidades de ejecución operativa en despliegue masivo y garantizar que la suscripción de actas móviles esté restringida a los supervisores y contratistas formalmente acreditados.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El dominio Más Despliegue gestiona la expansión de cobertura 4G/5G, tendido de fibra de transporte y adecuación de infraestructura. Los roles de firma deben asignarse con granularidad por tipología de proyecto y subproyecto, manteniendo estricta coherencia con la contrata (EECC) a la que pertenece el usuario.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador tiene abierta la ficha de edición del usuario (`HU-USR-003`) y selecciona la pestaña *"Configuración Más Despliegue"*.
- **Paso posterior en la operación (✅ Entregado):**  
  Al guardar los cambios, el usuario queda facultado para intervenir en las campañas, bandejas de lotes y circuitos de firma de Más Despliegue según las reglas asignadas.
- **Premisa de Estado Operativo:**  
  Cualquier firma realizada por un usuario de contrata solo tendrá validez para obras ejecutadas por su respectiva EECC asignada (`RN-USR-006`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pestaña de Configuración: Dominio MÁS DESPLIEGUE (+Despliegue)

| Bloque / Parámetro | Tipo de Control | ¿Obligatorio? | Opciones y Comportamiento Funcional | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Perfiles Más Despliegue** | Multi-select con tags | No | Catálogo de perfiles operativos de transporte y despliegue móvil (ej: `Gestor Despliegue Móvil`, `Planificador Transporte FO`, `Supervisor Campo Móvil`, `Consultor Reportes Móviles`, `Validador Actas Despliegue`). Selección múltiple anti-duplicados. | ✅ Dato entregado. |
| **Rol de Firma (Más Despliegue)** | Multi-select | No | Catálogo de 4 roles institucionales para suscripción de actas de certificación: `Rol 1 (Gerente)`, `Rol 2 (Jefe TDP)`, `Rol 3 (Jefe EECC)`, `Rol 4 (Supervisor)`. | ✅ Dato entregado. |
| **Proyectos a Firmar** | Multi-select con buscador | No | Catálogo de proyectos del dominio Más Despliegue: `MÓVIL`, `TRANSPORTE FO`, `ADECUACIONES`, `COBERTURA RURAL`, `CAPACIDAD 4G/5G`. Permite selección múltiple. | ✅ Dato entregado. |
| **Subproyectos a Firmar** | Multi-select con buscador | No | Catálogo dinámico de subproyectos correspondientes a los proyectos seleccionados en el dominio Más Despliegue. | ✅ Dato entregado. |
| **Botón GUARDAR CONFIGURACIÓN +DESPLIEGUE** | Botón Primario | **Sí** | Persiste la configuración de perfiles, proyectos y subproyectos de firma en la base de datos central. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | Solo administradores con scope autorizado pueden modificar privilegios. | ✅ Validado. |
| **`RN-GLO-005`** | **Circuito Jerárquico de Firmas** | Cumplimiento del orden de suscripción secuencial en las actas móviles. | ✅ Validado. |
| **`RN-USR-006`** | **Unicidad de EECC** | Los subproyectos y firmas quedan circunscritos a la EECC única del usuario. | ✅ Validado. |
| **`RN-USR-008`** | **Parametrización de Firmas +Despliegue** | Designación de roles, proyectos y subproyectos autorizados para rubricar actas. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-005`  
  *Texto oficial:* *"La parametrización del dominio Más Despliegue para el usuario {username} ha sido guardada correctamente."*
- **Mensaje de Confirmación:** `MSG-CNF-005`  
  *Texto oficial:* *"¿Confirma los cambios en los perfiles y proyectos de firma de Más Despliegue para el usuario {username}?"*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-011`: *"Debe seleccionar al menos un proyecto si ha indicado uno o más subproyectos a firmar."*
  - `MSG-ERR-012`: *"El usuario con rol Jefe EECC no puede firmar subproyectos que no pertenezcan al ámbito de su Empresa Colaboradora."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario Legacy de Configuración Más Despliegue
* **Archivo local:** `assets/configuracion_mas_despliegue_usuario.png`
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):** Pestaña con selectores múltiples para perfiles de transporte/móvil y asignación de proyectos y subproyectos autorizados para la firma de actas.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios
Característica: Parametrización de Dominio Más Despliegue, Scopes Móviles y Firma de Subproyectos

  @smoke @happy_path
  Escenario: Asignación exitosa de perfiles y subproyectos a firmar en Más Despliegue
    Dado que el administrador edita la pestaña de "Más Despliegue" de un usuario
    Cuando asigna los proyectos móviles y subproyectos autorizados para la firma de actas
    Y guarda la configuración
    Entonces el sistema persiste las atribuciones emitiendo el mensaje MSG-SUC-005

  @validation @negative
  Escenario: Bloqueo de firma de subproyectos ajenos a la Empresa Colaboradora
    Dado un usuario con rol "Jefe EECC" vinculado a la contrata "CONTRATA SUR"
    Cuando el administrador intenta asignarle subproyectos pertenecientes a otra contrata
    Entonces el sistema rechaza la asignación emitiendo el mensaje de error MSG-ERR-012
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 164 (`HL-134` / `HU-USR-005`)
- **Jira / Requerimiento:** `REQ-IAM-005 / HU-USR-005`
