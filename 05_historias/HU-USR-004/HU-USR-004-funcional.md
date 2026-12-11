---
id: HU-USR-004
title: "Especificación Funcional: Parametrización Fija, Perfiles Múltiples, Validación Presupuestal y Firmas"
domain: usuarios
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-004 -- Especificación Funcional: Parametrización Fija, Perfiles Múltiples, Validación Presupuestal y Firmas

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `usuarios` (Configuración y Parametrización para Red Fija)  
> **Módulo:** Registro y Gestión de Usuarios / Configuración Fija (`HL-134`)  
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
**Quiero** Parametrizar los perfiles operativos del dominio Fija, configurar la matriz escalonada de validación presupuestal (Proyecto x Jefatura Territorial x Nivel) y asociar los roles institucionales y subproyectos habilitados para la firma digital de Actas de Certificación  
**Para** Garantizar el control granular de autorizaciones sobre el gasto de inversión en obras de red fija a nivel nacional y asegurar el cumplimiento jerárquico secuencial de las firmas de liquidación de proyectos.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En las obras de telecomunicaciones de Red Fija (Planta Externa, Planta Interna, Diseños HFC y FTTH), las responsabilidades operativas y financieras están estrictamente segregadas. Un colaborador puede tener atribuciones para visar aspectos técnicos en Lima Centro, pero no contar con facultades para autorizar incrementos presupuestales en Arequipa o Cusco.

Para gobernar este ecosistema:
1. El Administrador accede a la pestaña *"Configuración Fija"* de la ficha del usuario.
2. Asigna perfiles funcionales de red fija mediante un selector múltiple de etiquetas (Tags).
3. Modela el alcance de aprobación de gastos mediante una matriz que relaciona **Proyectos**, **Jefaturas Territoriales** (de las 17 existentes en el país) y el **Nivel de Validación Presupuestal** (`Ninguno`, `Nivel 1: Revisión Inicial`, `Nivel 2: Aprobación Final`).
4. Designa el Rol de Firma Institucional (Gerente TDP, Jefe TDP, Jefe EECC, Supervisor) y los subproyectos específicos sobre los cuales su rúbrica digital quedará estampada en las actas de liquidación.

---

### 2.2 Solución funcional y matriz de controles de pantalla

#### Pestaña: "CONFIGURACIÓN DOMINIO FIJA"
| Bloque / Control | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Opciones |
| :--- | :--- | :---: | :--- |
| **Perfiles Fija** | Multi-select con tags | No | Opciones: `Consulta Fija`, `Planificador Fija`, `Gestor Obras Fija`, `Validador Liquidación`. Permite selección múltiple. |
| **Proyectos Presupuestales** | Multi-select con buscador | No | Catálogo de proyectos activos: `FTTH`, `HFC`, `TRANSPORTE`, `EMERGENCIAS`, `PLANTA EXTERNA`. |
| **Jefaturas Territoriales** | Multi-select con buscador | No | Catálogo de 17 jefaturas: Arequipa, Ayacucho, Cajamarca, Chiclayo, Chimbote, Cusco, Huancayo, Ica, Iquitos, Piura, Puno, Tacna, Trujillo, Lima Centro, Lima Este, Lima Norte, Lima Sur. Opción *"Seleccionar Todas"*. |
| **Nivel de Validación** | Dropdown Select | No | Opciones: `Ninguno`, `Nivel 1 (Revisión Inicial)`, `Nivel 2 (Aprobación Final de Gasto)`. |
| **Rol de Firma (Fija)** | Multi-select | No | `Rol 1 (Gerente TDP)`, `Rol 2 (Jefe TDP)`, `Rol 3 (Jefe EECC)`, `Rol 4 (Supervisor Integratel)`. |
| **Subproyectos a Firmar** | Multi-select con tags | No | Catálogo de subproyectos activos de Fija. Exigido si se asigna un Rol de Firma. |
| **Botón Guardar Configuración** | Botón Primario (Submit) | **Sí** | Valida consistencia presupuestal y de firmas, solicitando confirmación modal (`MSG-CNF-004`). |

---

### 2.3 Delimitación estricta de alcance

> 🚫 **FUERA DE ALCANCE PARA ESTA HISTORIA:**  
> - La configuración de proyectos móviles y de transporte corresponde a `HU-USR-005`.
> - Los datos civiles de identidad del usuario corresponden a `HU-USR-003`.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código Regla | Nombre de la Regla | Tipo / Severidad | Comportamiento Funcional | Mensaje Asociado |
| :--- | :--- | :---: | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | **Bloqueante** | Solo administradores autorizados pueden modificar permisos de Fija. | `MSG-ERR-001` |
| **`RN-GLO-005`** | **Circuito Jerárquico de Firmas** | **Gobernanza** | Orden secuencial de 4 niveles en actas: Nivel 1 EECC $\rightarrow$ Nivel 2 Supervisor $\rightarrow$ Nivel 3 Jefe TDP $\rightarrow$ Nivel 4 Gerente TDP. | N/A |
| **`RN-USR-006`** | **Unicidad de EECC en Firmas** | **Bloqueante** | Usuarios con `Rol 3: Jefe EECC` solo pueden visar obras de su propia Empresa Colaboradora. | N/A |
| **`RN-USR-007`** | **Validación Presupuestal Escalonada** | **Control Financiero** | Si se asigna Nivel 1 o 2, es obligatorio seleccionar al menos un proyecto y jefatura. | `MSG-ERR-009` |
| **`RN-USR-008`** | **Parametrización de Firmas Fija** | **Bloqueante** | Si se habilita un Rol de Firma Institucional, se debe vincular al menos un subproyecto. | `MSG-ERR-010` |

### Catálogo Oficial de Mensajes
* **`MSG-SUC-004`:** *"La parametrización del dominio Fija para el usuario {username} ha sido guardada exitosamente."* (Toast verde).
* **`MSG-CNF-004`:** *"¿Confirma la asignación de permisos y niveles presupuestales para el dominio Fija en el usuario {username}?"* (Modal confirmación).
* **`MSG-ERR-009`:** *"Debe seleccionar al menos un proyecto o jefatura si ha definido un Nivel de Validación Presupuestal mayor a Ninguno."* (Alerta validación).
* **`MSG-ERR-010`:** *"El rol de firma seleccionado requiere la asignación de al menos un subproyecto."* (Alerta validación).

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    A(["🟢 Inicio: Administrador selecciona pestaña 'Configuración Fija'"]) --> B["Carga perfiles y catálogos de Fija"]
    B --> C["Selecciona Perfiles Fija requeridos"]
    C --> D{"¿Desea configurar Validación Presupuestal?"}
    
    D -- "Sí" --> E["Selecciona Nivel 1 o Nivel 2"]
    E --> F{"¿Seleccionó proyectos y jefaturas?"}
    F -- "No" --> G["Presenta alerta MSG-ERR-009 y bloquea guardado"]
    G --> E
    F -- "Sí" --> H["Asocia proyectos y jefaturas territoriales"]
    
    D -- "No" --> I["Mantiene Nivel en 'Ninguno'"]
    H --> J{"¿Desea asignar Rol de Firma Digital?"}
    I --> J
    
    J -- "Sí" --> K["Selecciona Roles Institucionales (1 al 4)"]
    K --> L{"¿Asignó al menos un subproyecto a firmar?"}
    L -- "No" --> M["Muestra error MSG-ERR-010"]
    M --> K
    L -- "Sí" --> N["Asocia subproyectos elegibles"]
    
    J -- "No" --> O["Presiona 'Guardar Configuración Fija'"]
    N --> O
    O --> P["Despliega modal MSG-CNF-004"]
    P --> Q{"¿Confirma guardado?"}
    Q -- "No" --> R["Permanece en el formulario sin persistir"]
    Q -- "Sí" --> S["Persiste matriz relacional y emite MSG-SUC-004"]
    S --> T(["🔴 Fin: Permisos de Fija actualizados"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

* **Sección A (Perfiles Operativos):** Multiselect con buscador interactivo donde los perfiles seleccionados se muestran como badges removibles (ej: `[Validador Liquidación ✖]`, `[Gestor Obras Fija ✖]`).
* **Sección B (Matriz Presupuestal):** Bloque visual dividido en tres columnas: Proyectos, Jefaturas (con selector rápido "Todas las 17 Jefaturas") y Selector de Nivel de Aprobación.
* **Sección C (Gobernanza de Firma):** Selección de roles con distintivos de color (Nivel 1 a 4) y tabla de subproyectos vinculados para firma electrónica.

---

## 6. Posibles Escenarios Operativos

1. **Gestor Zonal de Red Primaria:** Colaborador asignado como validador de presupuesto Nivel 1 para proyectos `FTTH` y `HFC` exclusivamente en las jefaturas de `Arequipa`, `Cusco` y `Puno`.
2. **Supervisor de Obras Integratel:** Usuario con `Rol 4 (Supervisor)` autorizado para estampar firma digital en 12 subproyectos de despliegue masivo en `Lima Centro`.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios @fija @HU-USR-004
Característica: Parametrización de Dominio Fija, Validación Presupuestal y Roles de Firma

  @smoke @happy_path
  Escenario: Configuración exitosa de perfiles y roles de firma en red fija
    Dado que el administrador accede a la pestaña de configuración Fija del usuario "calvarado"
    Cuando selecciona los perfiles "GESTOR_OBRAS_FIJA" y "VALIDADOR_LIQUIDACION"
    And configura el nivel presupuestal "Nivel 2" con proyecto "FTTH" y jefatura "Lima Centro"
    And asigna el rol "Rol 2 (Jefe TDP)" vinculando el subproyecto "FTTH_B2B"
    And confirma la operación en el diálogo "MSG-CNF-004"
    Then el sistema actualiza la matriz de permisos de red fija
    And emite la notificación de éxito "MSG-SUC-004"

  @negative @validation
  Escenario: Rechazo de rol de firma sin subproyectos asociados
    Dado que el administrador selecciona el rol de firma "Rol 3 (Jefe EECC)"
    When intenta guardar sin asociar ningún subproyecto
    Then el sistema bloquea el guardado
    And emite la alerta de error "MSG-ERR-010"

  @negative @validation
  Escenario: Rechazo de nivel presupuestal sin proyectos ni jefaturas
    Dado que el administrador selecciona el nivel presupuestal "Nivel 1"
    When no selecciona proyectos ni jefaturas territoriales
    Then el sistema detiene la transacción mostrando el mensaje "MSG-ERR-009"
```

---

## 8. Evidencias Visuales y Referencias As-Is

* **Referencia As-Is:** Captura de la consola legacy documentada en `assets/configuracion_fija_usuario.png`.
* **Mejoras To-Be:** Matriz multinivel clara de presupuestos, validación previa antes de confirmar firmas y visualización por etiquetas dinámicas.

---

## 9. Dependencias Funcionales

* **Prerrequisito:** `HU-USR-001` (Bandeja DataTable), `HU-USR-003` (Identidad de Usuario).
* **Historias Relacionadas:** `HU-FIJ-001` (Subproyectos Fija), `HU-FIJ-010` (Firmantes EECC).

---

## 10. Quality Gates (DoR / DoD Funcional)

* **DoR:** Reglas `RN-USR-007` y `RN-USR-008` validadas en SSOT, flujo Mermaid y BDD aprobados.
* **DoD:** Interfaz Angular 17+ reactiva, validaciones cruzadas de presupuesto y firmas operativas, pruebas QA aprobadas.
