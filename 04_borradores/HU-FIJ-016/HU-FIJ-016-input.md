---
id: HU-FIJ-016
title: "Registro Individual de Itemplan O&M: Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M"
epic: Dominio Fija / Operaciones y Mantenimiento (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-007
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-039
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
---

# [INPUT BRIEF AVANZADO] HU-FIJ-016: Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión O&M -> Registro de Itemplan OIM  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_itemplan_oim.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional del sistema de registro O&M.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST target Spring Boot 3 pendiente de definición técnica.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-016` ✅ **[Dato Entregado]**
- **Título:** Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Módulo de Registro Obra O&M) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Operaciones y Mantenimiento -> Registro Obra OIM ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Registrador Averías / Gestor Mantenimiento ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Acceder al módulo de Registro de Itemplan O&M mediante la verificación del Permiso 405 en el árbol de seguridad, disponiendo de un catálogo de Proyectos cuya selección de Gerencias Institucionales se encuentre estrictamente delimitada a las 3 áreas autorizadas de mantenimiento de planta externa ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Restringir el ingreso a personal autorizado de O&M y evitar la imputación de obras de mantenimiento a gerencias de despliegue o proyectos masivos no correspondientes ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** El módulo de Registro de Itemplan O&M (OIM) atiende la creación de obras de reparación de cortes, robos, siniestros y mantenimientos preventivos y correctivos. A diferencia del formulario de despliegue estándar, el acceso a O&M requiere la evaluación previa del Permiso 405 y restringe las gerencias del proyecto.
- **Paso previo en la operación (✅ Entregado):** El usuario inicia sesión y el sistema valida su token JWT recuperando la estructura del árbol de permisos de sesión (`permisosArbol`).
- **Paso posterior en la operación (✅ Entregado):** Con el módulo cargado y la gerencia validada, el gestor procede a la selección de Territorio, asignación de contratista y verificación de tipología Coax/FO (`HU-FIJ-017`).
- **Premisa de Estado Operativo (✅ Entregado):** La validación de Permiso 405 es bloqueante. Si el usuario no cuenta con el permiso, el ítem de menú no se renderiza y cualquier intento de invocar la API devuelve error 403 Forbidden.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Verificación de Permiso RBAC 405 y Módulo Mantenimiento

| Control / Evento | Comportamiento Funcional | Estado Auditoría |
| :--- | :--- | :---: |
| **Evaluación Permiso 405** | Al cargar el menú lateral o solicitar la vista de Registro O&M, `Lib_utils::getHTMLPermisos` verifica si el token posee activo el `id_permiso = 405`. Si carece del permiso, oculta el menú y bloquea la navegación. | ✅ **[Dato Entregado]** |
| **Modo Mantenimiento (`RN-FIJ-034`)** | El interceptor de API evalúa `isBloqueadoRegistroIp()`. Si el Kill-Switch está activo, bloquea el formulario mostrando `MSG-FIJ-034`. | ✅ **[Dato Entregado]** |

### 3.2 Selector de Gerencia Institucional O&M (`RN-FIJ-039`)

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado Auditoría |
| :--- | :--- | :---: | :--- | :---: |
| **Gerencia O&M** | Selector desplegable (Dropdown) | **Sí** | Restringe la lista **exclusivamente** a las 3 gerencias autorizadas para obras de O&M: <br>1. `Gerencia de Operaciones y Mantenimiento Planta Externa (PEX)` <br>2. `Gerencia de Territorio STC Lima` <br>3. `Gerencia de Planta Externa y Despliegue`. <br>Las demás gerencias corporativas quedan excluidas del selector. | ✅ **[Dato Entregado]** |
| **Proyecto Filtrado** | Selector dependiente | **Sí** | Al elegir la Gerencia O&M, carga los proyectos activos asociados a dicha gerencia y excluye gerencias no elegibles. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Específicas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-039` - Restricción Exclusiva de Gerencias Institucionales O&M y Permiso 405:** El acceso al registro de Itemplan O&M exige contar con el Permiso 405 activo en la sesión. El formulario de alta limita obligatoriamente la selección de Proyectos a las gerencias PEX, STC Lima y Planta Externa/Despliegue, excluyendo cualquier otra gerencia corporativa.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-039`:** "Acceso denegado: El usuario no cuenta con el Permiso 405 de Gestión O&M para registrar obras de mantenimiento."
- **`MSG-FIJ-039A`:** "Filtro de Gerencia aplicado: Se presentan únicamente proyectos asignados a las Gerencias PEX, STC Lima o Planta Externa."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/oim/proyectos-elegibles` | `GET` | Consulta los proyectos activos filtrados por el Permiso 405 y las 3 gerencias de O&M. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M

  Escenario: Acceso permitido a usuario con Permiso 405
    Dado que el usuario tiene sesión activa y posee asignado el Permiso 405 en su token JWT
    Cuando navega a la opción "Registro de Itemplan O&M"
    Entonces el sistema permite la carga completa de la interfaz de usuario
    Y habilita los controles del formulario

  Escenario: Bloqueo de acceso por falta de Permiso 405
    Dado que el usuario no tiene asignado el Permiso 405
    Cuando intenta acceder a la ruta de Registro de Itemplan O&M
    Entonces la interfaz redirige a la página principal con el mensaje MSG-FIJ-039
    Y la API responde con estado HTTP 403 Forbidden

  Escenario: Filtrado exclusivo de las 3 gerencias autorizadas de O&M
    Dado que el gestor ingresa al selector de Gerencias del proyecto en el formulario O&M
    Cuando despliega la lista de opciones
    Entonces comprueba que solo se presentan la Gerencia PEX, STC Lima y Planta Externa y Despliegue
    Y verifica que las 7 gerencias restantes del catálogo general no se encuentran disponibles
```
