---
id: HU-FIJ-011
title: "Interfaz de Captura de Registro Itemplan Fija: Modo Mantenimiento, Cascada Proyecto-Subproyecto, Contexto Presupuestal y Cupos Preventivos"
epic: Dominio Fija / Gestion de Obras (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-CONSULTA-OBRAS"
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-003
  - HU-FIJ-005
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-038
status: Draft
priority: Critical
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-012
  - HU-FIJ-013
  - HU-FIJ-014
---

# [INPUT BRIEF AVANZADO] HU-FIJ-011: Interfaz de Captura, Modo Mantenimiento, Contexto Presupuestal y Cupos Preventivos

> **Estado del Documento:** Borrador Funcional - Auditado
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)
> **Fecha de Ingesta:** 2026-09-14
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestion Integratel -> Registro de Itemplan
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_individual_itemplan.md`
> **Leyenda de Auditoria:**
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde analisis del sistema legacy.
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST/OpenAPI target pendiente de definicion tecnica.

---

## 1. Identificacion del Requerimiento

- **Codigo / ID de Historia:** `HU-FIJ-011` ✅ **[Dato Entregado]**
- **Titulo:** Interfaz de Captura, Modo Mantenimiento, Cascada Proyecto-Subproyecto, Contexto Presupuestal y Cupos Preventivos ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean ✅ **[Dato Entregado]**
- **Modulo Funcional:** HubLean -> Gestion Integratel -> Registro Obra -> Pestaña Principal ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Gestor de Obra / Gestor OO.PP ✅ **[Dato Entregado]**
- **Accion / Necesidad (Quiero):** Acceder al formulario de alta de Itemplan Fija con verificacion previa de modo mantenimiento, seleccionar Proyecto y Subproyecto en cascada, visualizar en tiempo real el contexto de cupo disponible en la fase activa y recibir alerta preventiva si el cupo esta saturado antes de avanzar en el flujo ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Evitar registros en modulos bloqueados por mantenimiento y prevenir el desbordamiento de cupos planificados por fase antes de consumir recursos del formulario completo ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** El formulario de registro es la puerta de entrada al ciclo de vida de toda obra de Red Fija. Antes de renderizar los controles de captura, el sistema verifica activamente dos condiciones bloqueantes: (1) que el modulo no este en modo mantenimiento y (2) que el subproyecto seleccionado cuente con cupo disponible en la fase anual activa.
- **Paso previo en la operacion (✅ Entregado):** El Gestor Integratel con sesion activa y permisos `GESTOR`, `GESTOR DE OBRA` o `GESTOR OO.PP` navega desde el menu principal de HubLean a la ruta `Gestion Integratel -> Registro Obra`.
- **Paso posterior en la operacion (✅ Entregado):** Si el cupo esta disponible y el modo mantenimiento esta inactivo, el gestor avanza a la geolocalizacion del punto de intervencion (`HU-FIJ-012`), la cascada territorial (`HU-FIJ-013`) y la formalizacion de la obra (`HU-FIJ-014`).
- **Premisa de Estado Operativo (✅ Entregado):** Ambas validaciones (modo mantenimiento y cupo) son condiciones bloqueantes independientes. El modo mantenimiento bloquea todo el modulo. La saturacion de cupo bloquea solo el boton de confirmacion para el subproyecto saturado.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Verificacion de Modo Mantenimiento (Interceptor de API)

| Control / Evento | Comportamiento Funcional | Estado |
| :--- | :--- | :--- |
| **Carga inicial del modulo** | Al navegar a la ruta de Registro Obra, el sistema realiza una consulta al interceptor de API que verifica la bandera de modo mantenimiento del modulo. Si la bandera esta activa, bloquea la carga del formulario. | ✅ **[Dato Entregado]** |
| **Estado: Mantenimiento ACTIVO** | Todos los controles del formulario se deshabilitan. Se despliega el aviso `MSG-FIJ-034`: "El modulo de registro de obras se encuentra temporalmente en mantenimiento. No se pueden procesar solicitudes." El boton de guardado permanece oculto o deshabilitado. | ✅ **[Dato Entregado]** |
| **Estado: Mantenimiento INACTIVO** | El formulario carga correctamente con todos sus controles habilitados. Los catalogos de Proyectos y Empresa Electrica se pre-cargan en esta etapa. | ✅ **[Dato Entregado]** |
| **Activacion/Desactivacion** | Solo el perfil `ADMINISTRADOR` puede activar o desactivar el modo mantenimiento del modulo desde el panel de administracion del sistema. Esta operacion no es accesible para perfiles de Gestor. | ✅ **[Dato Entregado]** |

### 3.2 Selector de Proyecto

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Proyecto** | Selector desplegable (Dropdown) | **Si** | Muestra unicamente proyectos activos con subproyectos paquetizados de Planta Externa. Gerencias no elegibles (administrativas, sin obras de campo) quedan excluidas del catalogo mediante configuracion del sistema. Al seleccionar un proyecto, dispara la carga reactiva del catalogo de Subproyectos dependientes. | ✅ **[Dato Entregado]** |
| **Proyectos con Ruta** | Comportamiento condicional | No | Si el proyecto seleccionado tiene la configuracion de "con ruta", el campo `Cantidad de Rutas` se hace visible y obligatorio en el formulario de formalizacion (`HU-FIJ-014`). | ✅ **[Dato Entregado]** |
| **Proyecto HFC** | Comportamiento condicional | No | Si el proyecto es del tipo HFC (Proyecto ID 1), el campo `Item Madre` se hace visible en el formulario de formalizacion (`HU-FIJ-014`). | ✅ **[Dato Entregado]** |
| **Proyectos Transporte / Emergencias** | Comportamiento condicional | No | Para proyectos de Transporte (ID 8), Proyectos Varios (ID 43) y Emergencias (ID 148, 153), el selector `Requiere Cotizacion` se fuerza a `SI` y queda deshabilitado para edicion por el gestor. | ✅ **[Dato Entregado]** |
| **Proyecto Obra Publica** | Comportamiento condicional | No | Activa la seccion especifica de Obra Publica en el formulario de formalizacion (`HU-FIJ-014`): campos de Carta de Solicitud (PDF), Nombre del Cliente, Numero de Carta, Anio de la Carta, Departamento, Provincia y Distrito. | ✅ **[Dato Entregado]** |

### 3.3 Selector de Subproyecto y Contexto de Cupo

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Subproyecto** | Selector dependiente (Dropdown cascada) | **Si** | Carga los subproyectos activos del proyecto seleccionado. Al cambiar la seleccion de subproyecto, dispara simultaneamente: (1) consulta del contexto de cupo de la fase activa; (2) consulta del Factor de Medicion del subproyecto; (3) consulta de atributos Coaxial, FO y adjudicacion automatica del subproyecto. | ✅ **[Dato Entregado]** |
| **Contexto de Cupo en Pantalla** | Panel informativo de solo lectura | No | Muestra los valores de `Cantidad Planificada` y `Cantidad Registrada` para la fase activa del subproyecto seleccionado. Permite al gestor evaluar visualmente la disponibilidad antes de continuar el registro. | ✅ **[Dato Entregado]** |
| **Validacion Preventiva de Cupo** (`RN-FIJ-038`) | Logica de interfaz | Bloqueante | Si `cantRegistrada >= cantPlanificada` en la fase activa, el boton de guardado del formulario se deshabilita en pantalla. Se despliega el mensaje `MSG-FIJ-038A`: "Cupo preventivo agotado: El subproyecto {subproyecto} no cuenta con capacidad planificada disponible en la fase {fase}. Cupo planificado: {cantPlanificada} / Cupo registrado: {cantRegistrada}." Esta validacion opera en la capa de presentacion antes de cualquier envio al servidor. | ✅ **[Dato Entregado]** |
| **Cupo Disponible** | Condicion habilitadora | -- | Si `cantRegistrada < cantPlanificada`, el boton de guardado permanece habilitado y el gestor puede avanzar en el flujo. | ✅ **[Dato Entregado]** |

### 3.4 Fase y Proyeccion de SLA

| Control / Campo | Tipo | Obligatorio | Comportamiento Funcional | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Fase** | Campo de texto de solo lectura | **Si** | Fijado automaticamente con el anio en curso (`2026`). El gestor no puede modificarlo. Se usa como parametro de referencia para la consulta de cupo. | ✅ **[Dato Entregado]** |
| **Fecha de Inicio** | Selector de fecha (Date picker) | **Si** | Fecha planificada de inicio de la obra ingresada por el gestor. Al ingresar o modificar este valor, dispara el calculo automatico de la Fecha Prevista de Ejecucion. | ✅ **[Dato Entregado]** |
| **Fecha Prevista de Ejecucion** | Campo de fecha calculado | **Si** | Calculado automaticamente: `Fecha Inicio + SLA Dias del Subproyecto`. Valores de SLA posibles: 30 dias, 60 dias, 90 dias, 180 dias. Al completar el calculo, el sistema notifica con `MSG-FIJ-038B`: "Fecha prevista de ejecucion calculada automaticamente ({fecha_prevista}) en base al SLA de {dias} dias del subproyecto seleccionado." El gestor puede ajustar manualmente la fecha calculada si es requerido. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones

| Codigo | Nombre | Condicion Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | Autenticacion RBAC / JWT | Solo los perfiles `GESTOR`, `GESTOR DE OBRA` y `GESTOR OO.PP` con sesion activa pueden acceder al modulo de Registro Obra. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-034`** | Modo Mantenimiento Kill-Switch | Si la bandera de modo mantenimiento del modulo esta activa, el interceptor de API bloquea la carga del formulario y el sistema muestra `MSG-FIJ-034`. Ningun perfil de Gestor puede eludir este bloqueo. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-038` (parte A)** | Control Preventivo de Cupo de Fase | Si `cantRegistrada >= cantPlanificada` para el subproyecto y fase activos, el boton de confirmacion se deshabilita en la interfaz de usuario. Muestra `MSG-FIJ-038A`. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-038` (parte B)** | Proyeccion SLA de Fecha Prevista | Al ingresar la Fecha de Inicio, el sistema calcula `Fecha Prevista = Fecha Inicio + SLA Dias`. Notifica el resultado con `MSG-FIJ-038B`. El gestor puede editar la fecha calculada. | ✅ **[Dato Entregado]** |

---

## 5. Mensajeria del Sistema

| Codigo | Tipo | Texto Oficial | Condicion de Disparo |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-034` | Alerta | "El modulo de registro de obras se encuentra temporalmente en mantenimiento. No se pueden procesar solicitudes." | Bandera de modo mantenimiento activa al cargar el modulo. |
| `MSG-FIJ-038A` | Error / Bloqueante | "Cupo preventivo agotado: El subproyecto {subproyecto} no cuenta con capacidad planificada disponible en la fase {fase}. Cupo planificado: {cantPlanificada} / Cupo registrado: {cantRegistrada}." | `cantRegistrada >= cantPlanificada` al seleccionar subproyecto. |
| `MSG-FIJ-038B` | Informativo | "Fecha prevista de ejecucion calculada automaticamente ({fecha_prevista}) en base al SLA de {dias} dias del subproyecto seleccionado." | Al calcular la Fecha Prevista al ingresar Fecha de Inicio. |

---

## 6. Fuera de Alcance de esta Historia

- La geolocalizacion del punto de intervencion y el mapa interactivo se especifican en `HU-FIJ-012`.
- La cascada territorial Central -> Zonal -> EECC y la nomenclatura del plan se especifican en `HU-FIJ-013`.
- La formalizacion de la obra (archivo de sustento, codigo de Itemplan, bifurcacion de estados) se especifica en `HU-FIJ-014`.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @gestion_obras
Característica: Interfaz de Captura, Modo Mantenimiento, Cascada Proyecto-Subproyecto y Cupos Preventivos

  @smoke @happy_path
  Escenario: Carga exitosa del formulario con cupo disponible y cálculo de SLA
    Dado que el gestor ingresa al módulo de Registro de Obra Fija
    Y el modo mantenimiento del sistema se encuentra inactivo
    Cuando selecciona un Proyecto activo y un Subproyecto con cupo disponible en la fase "2026"
    Y completa la Fecha de Inicio de obra
    Entonces el sistema mantiene habilitado el botón de avance
    Y calcula automáticamente la Fecha Prevista de Ejecución sumando el SLA en días del subproyecto
    Y emite la notificación informativa MSG-FIJ-038B

  @validation @negative
  Escenario: Bloqueo de formulario por activación del Modo Mantenimiento (Kill-Switch)
    Dado que la bandera de modo mantenimiento de Fija se encuentra activa en el sistema
    Cuando un gestor intenta cargar la vista de Registro de Itemplan Fija
    Entonces el formulario deshabilita todos sus controles de captura
    Y presenta la alerta bloqueante MSG-FIJ-034 impidiendo el procesamiento de solicitudes

  @validation @negative
  Escenario: Bloqueo preventivo en interfaz por saturación de cupo en la fase activa
    Dado que el gestor selecciona un subproyecto cuya cantidad registrada alcanzó el cupo planificado
    Cuando el formulario evalúa la capacidad del subproyecto
    Entonces deshabilita el botón de confirmación en la interfaz de usuario
    Y despliega la alerta preventiva MSG-FIJ-038A sin enviar peticiones transaccionales
```

---

## 8. Auditoria de Brechas

- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Endpoint REST target `GET /api/v1/fija/modulo/estado-mantenimiento` - contrato OpenAPI 3.0 pendiente del CoE de Gobierno API.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Endpoint REST target `GET /api/v1/fija/proyectos/elegibles` - parametros de filtro de gerencias a confirmar con Arquitectura.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Endpoint REST target `GET /api/v1/fija/subproyectos/{idProyecto}` - esquema de respuesta con atributos de Factor de Medicion, Coaxial, FO y adjudicacion automatica pendiente.
- ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Endpoint REST target `GET /api/v1/fija/subproyectos/{idSubproyecto}/cupo?fase={anio}` - esquema de respuesta con cantPlanificada y cantRegistrada pendiente.

---

## 9. Referencias y Trazabilidad

- **Flujo de Proceso:** `02_contexto/flujos/fija/registro_individual_itemplan.md` (FLUJO-FIJ-REGISTRO-INDIVIDUAL)
- **Reglas:** `01_glosario/reglas_negocio/fija.md` (RN-FIJ-034, RN-FIJ-038)
- **Mensajes:** `01_glosario/dominios/fija.md` (MSG-FIJ-034, MSG-FIJ-038A, MSG-FIJ-038B)
- **Matriz de Dominio:** `02_contexto/matrices/matriz_fija.csv` (Fila 11)
- **Macro-Proceso:** `PO-001`
- **Figma / UX:** ⚠️ `[FALTA AGREGAR / POR DEFINIR]`
