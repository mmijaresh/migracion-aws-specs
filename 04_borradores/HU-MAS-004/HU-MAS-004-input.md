---
id: HU-MAS-004
title: Parametrización Técnica Móvil, Estaciones sin Ancla y Control de Cupos de Itemplan por Fase Anual
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
applicable_business_rules:
  - RN-GLO-001
  - RN-MAS-001
  - RN-MAS-014
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `mas_despliegue` (Más Despliegue / Subproyectos Móvil)  
> **Fecha de Traspaso:** 2026-09-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, catálogos pendientes o definiciones abiertas.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-004` ✅ [Dato Entregado]
- **Título de la Historia:** Parametrización Técnica Móvil, Estaciones sin Ancla y Control de Cupos de Itemplan por Fase Anual ✅ [Dato Entregado]
- **Sistema Origen (Legacy):** HubLean Legacy - Módulo Mantenimiento Subproyecto / Modal Edición ✅ [Dato Entregado]
- **Módulo Funcional:** Mantenimiento de Subproyectos / Modal Configuración / Tab 1 "Datos del Sub-Proyecto" ✅ [Dato Entregado]
- **Rol de Usuario (Como):** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE` / `idRol = 1`) ✅ [Dato Entregado]
- **Acción / Necesidad (Quiero):** Configurar los atributos esenciales del subproyecto móvil (proyecto, nombre, tipo de planta, SLA, promotor, estaciones técnicas sin ancla) y parametrizar los cupos máximos de Itemplans permitidos para la fase anual en curso. ✅ [Dato Entregado]
- **Valor / Beneficio (Para):** Establecer los límites de capacidad operativa por fase anual y garantizar la correcta tipificación técnica de las obras celulares de Más Despliegue. ✅ [Dato Entregado]

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En Más Despliegue, la planificación de obras se organiza en fases anuales presupuestales. Cada subproyecto debe tener un cupo planificado (`Cant Planificada`) para la fase activa que controle cuántos Itemplans pueden registrarse (`Cant Registrada`). A nivel técnico, a diferencia del dominio Fija, las estaciones técnicas móviles operan con un catálogo reducido y ninguna estación asume el rol de "Estación Ancla".
- **Paso previo en la operación (✅ Entregado):**  
  El usuario hace clic en el botón "Editar" de un subproyecto activo en la bandeja DataTable (`HU-MAS-002`) o pulsa "Nuevo Subproyecto Móvil", abriendo el modal de configuración en el Tab 1 "Datos del Sub-Proyecto".
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario completa la parametrización técnica y cupos de fase, y navega hacia los tabs de Banderas (`HU-MAS-005`), Firmas (`HU-MAS-006`) u Opciones Adicionales (`HU-MAS-007`) para completar el guardado global.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - Las fases anuales históricas (pasadas) deben mostrarse en modo solo lectura (`-`).
  - La fase anual actual (año 2026 en curso) permite editar la `Cant Planificada`.
  - Si en tiempo de ejecución operativa `Cant Registrada >= Cant Planificada`, el sistema bloquea inmediatamente la creación de nuevos Itemplans en este subproyecto (`RN-MAS-014`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Campos del Tab 1: "Datos del Sub-Proyecto"
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **PROYECTO** | Selector Simple (Dropdown)| **Sí** | Despliega la lista de proyectos activos de Más Despliegue. Carga el ID y nombre del proyecto padre. | ✅ [Dato Entregado] |
| **SUBPROYECTO** | Input de texto | **Sí** | Nombre asignado al subproyecto. Aplica sanitización UTF-8 y validación `trim()` eliminando espacios en extremos. | ✅ [Dato Entregado] |
| **TIPO PLANTA** | Selector Desplegable | **Sí** | Clasificación de planta (ej. Energía, Tecnología). Requiere catálogo cerrado. | ⚠️ **[PENDIENTE DEFINICIÓN EXHAUSTIVA DE CATÁLOGO]** |
| **TIEMPO** | Selector Cerrado | **Sí** | SLA de ejecución operativa. Valores restringidos: `30 days`, `60 days`, `90 days`. | ✅ [Dato Entregado] |
| **PROMOTOR** | Selector Desplegable | **Sí** | Área promotora solicitante (ej. Tecnología, B2B, Mayorista). | ⚠️ **[PENDIENTE DEFINICIÓN DE CATÁLOGO PROMOTORES MÓVIL]** |
| **ESTACIONES** | Selector Múltiple (Select2) | **Sí** | Catálogo reducido de estaciones técnicas de Más Despliegue. **Regla**: Ninguna estación tiene categoría de "Estación Ancla". | ✅ [Dato Entregado] |

### 3.2 Tabla de Control de Cupos: "Cantidad de Itemplan por Fase"
| Columna / Elemento | Tipo de Componente | Comportamiento en Modo Lectura (Fases Pasadas) | Comportamiento en Modo Edición (Fase Actual 2026) | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- | :--- |
| **Fase** | Texto / Etiqueta | Muestra el año de la fase histórica (ej. 2023, 2024, 2025). | Muestra el año de la fase en curso (`2026`). | ✅ [Dato Entregado] |
| **Cant Planificada**| Input Numérico (Entero) | Bloqueado / Solo lectura con guion (`-`) o valor histórico inmutable. | Campo editable para ingresar el cupo entero positivo ($\ge 0$). | ✅ [Dato Entregado] |
| **Cant Registrada** | Entero / Badge | Contador acumulado de Itemplans creados en dicha fase histórica. | Contador reactivo acumulado en tiempo real de Itemplans registrados. | ✅ [Dato Entregado] |

> 🚫 **Fuera de Alcance para esta HU:** La configuración de opciones operativas (Código Sitio, Opex/Capex, Sisego, OC Bolsa) se especifica en `HU-MAS-005`. La gobernanza de firmas se especifica en `HU-MAS-006`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría de Parámetros** | Todo cambio en los parámetros técnicos y cupos genera un evento delta en la auditoría. | ✅ [Validado] |
| **`RN-MAS-001`** | **Integridad de Parámetros** | Subproyecto y Proyecto deben pertenecer estrictamente al dominio Más Despliegue. | ✅ [Validado] |
| **`RN-MAS-014`** | **Control de Cupos por Fase Anual** | En Más Despliegue, si `Cant_Registrada >= Cant_Planificada` para la fase activa, se bloquea la creación de nuevos Itemplans. | ✅ [Validado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-014`: *"Se ha alcanzado el cupo máximo planificado para la fase activa. No es posible crear nuevos Itemplans en este subproyecto."*
  - `MSG-MAS-ERR-005`: *"El nombre del subproyecto es obligatorio y no debe contener caracteres especiales inválidos."*
  - `MSG-MAS-ERR-006`: *"Debe seleccionar al menos una estación técnica para el subproyecto móvil."*
  - `MSG-MAS-ERR-007`: *"La cantidad planificada para la fase actual debe ser un valor numérico entero mayor o igual a la cantidad ya registrada."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal Configuración Tab 1 Datos del Subproyecto y Tabla Fases As-Is
* **Archivo local:** [`assets/modal_subproyecto_tab1_datos.png`](assets/modal_subproyecto_tab1_datos.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Captura del formulario del Tab 1 mostrando selectores de Proyecto, Subproyecto, Tipo Planta, Tiempo SLA, Promotor, Estaciones sin ancla y la tabla inferior de cupos de Itemplan por fase anual.
* **Comportamiento esperado en el nuevo sistema:** Componente de formulario Angular Reactive Forms con validadores síncronos y asíncronos y grid de fases responsivo.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @mantenimiento_subproyectos_movil
Característica: Parametrización Técnica Móvil, Estaciones sin Ancla y Cupos de Fase

  @smoke @happy_path
  Escenario: Configuración de cupo anual para la fase activa 2026
    Dado que el usuario edita un subproyecto móvil en el Tab 1 "Datos del Sub-Proyecto"
    Cuando ingresa una cantidad planificada de 120 obras para la fase "2026"
    Y guarda los cambios
    Entonces el sistema persiste el cupo anual
    Y habilita la creación de obras hasta dicho límite numérico

  @validation @negative
  Escenario: Bloqueo transaccional de creación de obra al superar el cupo planificado
    Dado un subproyecto con 50 obras registradas y un cupo planificado de 50 para la fase "2026"
    Cuando un gestor intenta crear un nuevo Itemplan para este subproyecto
    Entonces el sistema restringe el alta emitiendo el mensaje MSG-MAS-014
```

---

## 8. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://hublean.telefonica.com.pe/mantenimiento/subproyecto#datos`
- **Jira / Ticket Origen:** `MAS-REQ-004`
- **Módulo Origen:** Módulo de Mantenimiento Subproyectos (Más Despliegue)
