---
id: HU-USR-005
title: "Especificación Funcional: Parametrización Más Despliegue, Perfiles Móviles, Firmas y Gobernanza EECC"
domain: usuarios
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-005 -- Especificación Funcional: Parametrización Más Despliegue, Perfiles Móviles, Firmas y Gobernanza EECC

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `usuarios` (Configuración y Parametrización para Más Despliegue / Móvil)  
> **Módulo:** Registro y Gestión de Usuarios / Configuración Más Despliegue (`HL-134`)  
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
**Quiero** Parametrizar los perfiles de acceso para las operaciones de Más Despliegue (Transporte FO, Red Móvil Celular, Adecuaciones de Sitio) y asociar los roles institucionales junto con los proyectos y subproyectos específicos autorizados para la firma digital de actas  
**Para** Delimitar las atribuciones operativas en campañas de despliegue masivo y garantizar que la firma de Actas de Certificación móvil esté reservada a los supervisores y contratistas formalmente acreditados en su Empresa Colaboradora.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
El dominio de Más Despliegue (Plan Obra 2.1) administra los proyectos de telecomunicaciones celulares, tendido de fibra óptica de transporte para estaciones base y adecuación electromecánica de nodos móviles.

Para garantizar la correcta trazabilidad contractual:
1. El Administrador accede a la pestaña *"Configuración Más Despliegue"* en la ficha del usuario.
2. Selecciona los perfiles funcionales requeridos (ej: `Gestor Despliegue Móvil`, `Planificador Transporte FO`, `Supervisor Campo`).
3. Asigna los Roles Institucionales de Firma (Rol 1 al 4) y filtra los proyectos y subproyectos móviles autorizados.
4. Aplica el principio de Empresa Colaboradora Unitaria (`RN-USR-006`): si el usuario pertenece a una contrata (ej: Cobra), solo puede firmar subproyectos asignados contractualmente a dicha empresa.

---

### 2.2 Solución funcional y matriz de controles de pantalla

#### Pestaña: "CONFIGURACIÓN MÁS DESPLIEGUE"
| Bloque / Control | Tipo de Control UI | ¿Obligatorio? | Opciones y Comportamiento |
| :--- | :--- | :---: | :--- |
| **Perfiles Más Despliegue** | Multi-select con tags | No | Opciones: `Gestor Despliegue Móvil`, `Planificador Transporte FO`, `Supervisor Campo Móvil`, `Consultor Reportes Móviles`, `Validador Actas Despliegue`. |
| **Rol de Firma (Más Despliegue)** | Multi-select | No | Opciones: `Rol 1 (Gerente TDP)`, `Rol 2 (Jefe TDP)`, `Rol 3 (Jefe EECC)`, `Rol 4 (Supervisor Integratel)`. |
| **Proyectos a Firmar** | Multi-select con buscador | No | Catálogo de proyectos móviles: `MÓVIL`, `TRANSPORTE FO`, `ADECUACIONES`, `COBERTURA RURAL`, `CAPACIDAD 4G/5G`. |
| **Subproyectos a Firmar** | Multi-select con tags | No | Subproyectos filtrados dinámicamente según los proyectos seleccionados. Obligatorio si se asigna un rol de firma. |
| **Botón Guardar Configuración** | Botón Primario (Submit) | **Sí** | Valida consistencia y solicita confirmación (`MSG-CNF-005`). |

---

### 2.3 Delimitación estricta de alcance

> 🚫 **FUERA DE ALCANCE PARA ESTA HISTORIA:**  
> - La parametrización de presupuestos y proyectos de Red Fija corresponde a `HU-USR-004`.
> - La creación y gestión del catálogo de subproyectos móviles corresponde a `HU-MAS-002` a `HU-MAS-007`.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código Regla | Nombre de la Regla | Tipo / Severidad | Comportamiento Funcional | Mensaje Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | **Bloqueante** | Solo administradores con scope autorizado pueden modificar privilegios. | `MSG-ERR-001` |
| **`RN-GLO-005`** | **Circuito Jerárquico de Firmas** | **Gobernanza** | Secuencia estricta de 4 niveles para la firma de actas de certificación en proyectos móviles. | N/A |
| **`RN-USR-006`** | **Unicidad de EECC en Firmas** | **Bloqueante** | Subproyectos y firmas circunscritos estrictamente a la EECC única del colaborador. | `MSG-ERR-012` |
| **`RN-USR-008`** | **Parametrización de Firmas Móviles** | **Validación** | Si se selecciona un rol de firma, es obligatorio vincular proyectos y subproyectos. | `MSG-ERR-011` |

### Catálogo Oficial de Mensajes
* **`MSG-SUC-005`:** *"La parametrización del dominio Más Despliegue para el usuario {username} ha sido guardada correctamente."* (Toast verde).
* **`MSG-CNF-005`:** *"¿Confirma los cambios en los perfiles y proyectos de firma de Más Despliegue para el usuario {username}?"* (Modal confirmación).
* **`MSG-ERR-011`:** *"Debe seleccionar al menos un proyecto si ha indicado uno o más subproyectos a firmar."* (Alerta validación).
* **`MSG-ERR-012`:** *"El usuario con rol Jefe EECC no puede firmar subproyectos que no pertenezcan al ámbito de su Empresa Colaboradora."* (Alerta bloqueo).

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    A(["🟢 Inicio: Administrador selecciona pestaña 'Más Despliegue'"]) --> B["Carga perfiles y proyectos móviles"]
    B --> C["Selecciona Perfiles de Despliegue"]
    C --> D{"¿Desea asignar Rol de Firma Móvil?"}
    
    D -- "Sí" --> E["Selecciona Rol de Firma (Roles 1 al 4)"]
    E --> F["Selecciona Proyectos Móviles a Firmar"]
    F --> G["Selecciona Subproyectos específicos"]
    G --> H{"¿Usuario es EECC y subproyecto pertenece a su contrata?"}
    H -- "No" --> I["Presenta alerta MSG-ERR-012 y bloquea guardado"]
    I --> G
    H -- "Sí" --> J["Presiona 'Guardar Configuración'"]
    
    D -- "No" --> J
    J --> K["Despliega modal MSG-CNF-005"]
    K --> L{"¿Confirma guardado?"}
    L -- "No" --> M["Permanece en el formulario"]
    L -- "Sí" --> N["Persiste matriz relacional y emite MSG-SUC-005"]
    N --> O(["🔴 Fin: Privilegios de Más Despliegue actualizados"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

* **Selector de Perfiles:** Badges temáticos para transporte y móvil con selector en tiempo real.
* **Sección de Proyectos y Subproyectos:** Selector en cascada: al marcar el proyecto `MÓVIL`, la lista de subproyectos solo muestra tipologías celulares (`4G`, `5G`, `Small Cells`).
* **Indicador de Gobernanza de EECC:** En usuarios de contrata, se muestra una leyenda superior informativa: *"Usuario adscrito a: COBRA PERÚ S.A. Las firmas solo serán válidas para sus obras asignadas."*

---

## 6. Posibles Escenarios Operativos

1. **Jefe de Cuadrilla Móvil:** Supervisor de EECC autorizado para visar el acta técnica inicial (`Rol 3`) en subproyectos de transporte de fibra óptica en estaciones base.
2. **Gerente de Infraestructura Móvil TDP:** Usuario con `Rol 1 (Gerente)` facultado para el cierre y aprobación final de actas en todos los proyectos de despliegue móvil a nivel nacional.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios @mas_despliegue @HU-USR-005
Característica: Parametrización de Más Despliegue, Scopes Móviles y Firmas

  @smoke @happy_path
  Escenario: Asignación exitosa de perfiles y subproyectos en Más Despliegue
    Dado que el administrador accede a la configuración Más Despliegue del usuario "calvarado"
    Cuando asigna los perfiles "GESTOR_DESPLIEGUE_MOVIL" y "SUPERVISOR_CAMPO_MOVIL"
    And asigna el rol "Rol 4 (Supervisor)" con proyectos "MÓVIL" y subproyectos "5G_RADIO_ACCESS"
    And confirma en el modal "MSG-CNF-005"
    Entonces el sistema persiste las atribuciones y confirma con "MSG-SUC-005"

  @negative @validation
  Escenario: Bloqueo de firma en subproyectos ajenos a la Empresa Colaboradora
    Dado un usuario con rol "Rol 3 (Jefe EECC)" adscrito a "COBRA PERÚ S.A."
    When el administrador intenta asignarle un subproyecto de "COMFICA"
    Then el sistema bloquea la asignación
    And presenta el mensaje de error "MSG-ERR-012"
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Referencia As-Is:** Captura documentada en `assets/configuracion_mas_despliegue_usuario.png`.
* **Mejoras To-Be:** Filtro contextual en cascada de subproyectos según proyecto padre y control preventivo de unicidad de EECC.

---

## 9. Dependencias Funcionales

* **Prerrequisito:** `HU-USR-001` (Bandeja DataTable), `HU-USR-003` (Identidad de Usuario).
* **Historias Relacionadas:** `HU-MAS-001` (Obras Móviles), `HU-MAS-006` (Gobernanza Firmas Móvil).

---

## 10. Quality Gates (DoR / DoD Funcional)

* **DoR:** Reglas `RN-USR-006` y `RN-USR-008` en SSOT, flujo Mermaid y criterios Gherkin aprobados.
* **DoD:** Interfaz Angular 17+ reactiva, validaciones en cascada operativas y pruebas QA en verde.
