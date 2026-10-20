---
id: HU-FIJ-027
title: Mantenimiento de Relación de Partidas Paquetizadas por Estación y Tipo Preciario
epic: HL-133
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_PARTIDAS_PAQUETIZADAS"
bounded_context: Mantenimiento de Preciarios y Partidas Paquetizadas
antecessor_stories:
  - HU-FIJ-001
  - HU-FIJ-003
  - HU-FIJ-009
successor_stories:
  - HU-FIJ-028
participants_raci:
  - Rol A: Gestor de Ingeniería / Administrador de Preciarios
  - Rol R: Administrador del Sistema / Gestor GETEC
  - Rol C: Gestores de Obra Integratel
  - Rol I: Auditores Financieros y Control Presupuestal
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-051
  - RN-FIJ-052
status: Draft
priority: Alta
parent_epic: HL-133
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Mantenimiento de Preciarios)  
> **Fecha de Traspaso:** 2026-09-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su audio, capturas y sistema legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o inconsistencias por precisar en contratos target.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-027`  
  *(✅ Identificado en el correlativo consecutivo libre del dominio `fija`).*
- **Título de la Historia:** Mantenimiento de Relación de Partidas Paquetizadas por Estación y Tipo Preciario  
  *(✅ Identificado a partir del módulo "Partidas Paquetizadas x Estación" y Tipo Preciario).*
- **Sistema Origen (Legacy):** Plan Obra 2.0 / `http://po.localhost/obra2.0/PqtPartidasPaquetizadasXEstacion/main`  
  *(✅ Identificado en la ruta declarada).*
- **Módulo Funcional:** Mantenimiento > Mantenimiento Tipo Preciario / Partidas Paquetizadas x Estación  
  *(✅ Identificado en el menú de navegación de pantalla).*
- **Rol de Usuario (Como):** Gestor de Ingeniería / Administrador de Preciarios / Gestor GETEC  
  *(✅ Identificado según las atribuciones de configuración de catálogo).*
- **Acción / Necesidad (Quiero):** Administrar, consultar, registrar, editar y eliminar las relaciones parametrizadas entre Partidas Paquetizadas (PQT), Tipo de Preciario, Estación Técnica y Módulo de Aplicación.  
  *(✅ Detallado en el audio funcional e inspección de pantalla).*
- **Valor / Beneficio (Para):** Garantizar la correcta valorización automática de mano de obra y materiales por estación durante la cotización y liquidación de obras paquetizadas en Red Fija.  
  *(✅ Beneficio operativo declarado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El catálogo de Partidas Paquetizadas x Estación establece la matriz de equivalencias entre las partidas de baremo PQT (ej: `PQT-0001 | DISEÑO FO`, `PQT-0002 | LICENCIA FO`, `PQT-0003 | TENDIDO FO`, `PQT-0005 | DISEÑO COAXIAL`), el Tipo de Preciario asignado (`CELADOR`, `EMPALMADOR FO`, `EMPALMADOR COAXIAL`, `CANALIZADOR OC`, `PLANTA EXTERNA`, `PLANTA INTERNA`, `INTEGRAL`, `INTEGRAL OVERLAY`, `INTEGRAL MEGAPROYECTO`, `INTEGRAL OVERLAY MEGAPROYECTO`, `INTEGRAL CTO ADICIONAL`, `ATENCIÓN AL CLIENTE`), la Estación técnica (`FO`, `COAXIAL`, `DC`, `UM`, etc.) y el Módulo de Aplicación Operativa (`DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL`).

- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa al portal HubLean con rol de Administrador o Gestor de Preciarios, navega al menú "Mantenimiento > Mantenimiento Tipo Preciario" o "Relación por Partida Pqt".

- **Paso posterior en la operación (✅ Entregado):**  
  Al registrar o actualizar una relación de partida paquetizada, el motor de cotización y liquidación de obras (`HU-FIJ-003`, `HU-FIJ-022`) consume este catálogo para validar la tarifa y estación correspondiente al generar POs en SAP.

- **Flujo de Proceso Asociado:**  
  Consolidado en [`02_contexto/flujos/fija/mantenimiento_subproyectos.md`](../../02_contexto/flujos/fija/mantenimiento_subproyectos.md).

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Filtros y Botones de Cabecera

| Campo / Control | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Buscar registros...** | Input Text (Search) | No | Filtrado reactivo en vivo sobre todas las columnas de la grilla. | ✅ Dato entregado. |
| **Show X entries** | Dropdown Selector | No | Paginación de tabla (10, 25, 50, 100 registros por página). | ✅ Dato entregado. |
| **Botón CONSULTAR** | Botón Primario | **Sí** | Recarga y refresca la lista completa de partidas paquetizadas x estación. | ✅ Dato entregado. |
| **Botón NUEVO** | Botón Éxito (Verde) | **Sí** | Despliega el modal de creación "Partidas Paquetizadas x Estación". | ✅ Dato entregado. |

---

### 3.2 Grilla de Resultados (7 Columnas Operativas)

| Columna en Grilla | Tipo de Datos | Descripción / Ejemplo | ⚠️ Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **NRO** | Secuencial | Número correlativo de fila (ej: `1`, `2`, `3`). | ✅ Dato entregado. |
| **CÓDIGO** | Texto | Código maestro de la partida PQT (ej: `PQT-0001`, `PQT-0002`, `90000-06`). | ✅ Dato entregado. |
| **PARTIDA** | Texto | Denominación funcional de la partida (ej: `DISEÑO FO`, `LICENCIA FO`, `TENDIDO FO`). | ✅ Dato entregado. |
| **DESCRIPCIÓN** | Texto | Detalle descriptivo extendido de la partida PQT. | ✅ Dato entregado. |
| **TIPO PRECIARIO** | Texto | Tipo de preciario configurado (ej: `CELADOR`, `EMPALMADOR FO`, `CANALIZADOR OC`). | ✅ Dato entregado. |
| **ESTACIÓN** | Texto | Sigla de la estación técnica (ej: `FO`, `COAXIAL`, `DC`, `UM`). | ✅ Dato entregado. |
| **ACCIONES** | Botones Acción | Botón `[Editar]` (Azul) y Botón `[Eliminar]` (Rojo/Rosado). | ✅ Dato entregado. |

---

### 3.3 Modal Formulario: "Partidas Paquetizadas x Estación" (Creación / Edición)

| Campo en Modal | Tipo de Control UI | ¿Obligatorio? | Valores / Opciones Configurables | ⚠️ Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **PARTIDA PQT** | Dropdown Search | **Sí** | Buscador relacional de partidas PQT (ej: `PQT-0001 \| DISEÑO FO`). | ✅ Dato entregado. |
| **Descripción** | Input Text | **Sí** | Texto libre descriptivo de la partida. | ✅ Dato entregado. |
| **TIPO PRECIARIO** | Dropdown Select | **Sí** | Opciones: `CELADOR`, `EMPALMADOR COAXIAL`, `EMPALMADOR FO`, `CANALIZADOR OC`, `PLANTA EXTERNA`, `PLANTA INTERNA`, `INTEGRAL`, `INTEGRAL OVERLAY`, `INTEGRAL MEGAPROYECTO`, `INTEGRAL OVERLAY MEGAPROYECTO`, `INTEGRAL CTO ADICIONAL`, `ATENCIÓN AL CLIENTE`. | ✅ Dato entregado. |
| **ESTACIÓN** | Dropdown Select | **Sí** | Opciones de estación técnica del dominio Red Fija (ej: `FO`, `COAXIAL`, `DC`, `UM`). | ✅ Dato entregado. |
| **APLICAR A MÓDULO** | Radio Group | **Sí** | Opciones exclusivas: `DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL`. | ✅ Dato entregado. |
| **[Aceptar]** | Botón Primario (Azul) | **Sí** | Valida precondiciones y guarda la asignación en el sistema. | ✅ Dato entregado. |
| **[Cerrar]** | Botón Secundario (Gris) | No | Cierra el modal sin guardar cambios. | ✅ Dato entregado. |

---

### 3.4 Modal de Confirmación de Eliminación

| Control / Elemento | Tipo de Componente | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Título Modal** | Cabecera Alert | *"Partidas Paquetizadas x Estación"* |
| **Mensaje** | Texto | *"¿Está seguro de eliminar la partida paquetizada?"* |
| **[Aceptar]** | Botón Primario | Ejecuta la baja lógica o eliminación y refresca la grilla. |
| **[Cancelar / Cerrar]** | Botón Secundario | Cancela la acción de borrado. |

---

## 4. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Control de Acceso RBAC** | El usuario debe poseer el rol autorizado para administrar preciarios del dominio Fija. | ✅ Validado. |
| **`RN-GLO-002`** | **Autenticación Bearer JWT** | Transmitir token JWT activo con scopes de administración de preciarios. | ✅ Validado. |
| **`RN-FIJ-001`** | **Identificación Única de Partida** | El código de la partida PQT debe mantener formato correlativo único (`PQT-XXXX`). | ✅ Validado. |
| **`RN-FIJ-051`** | **Unicidad de Relación Partida-Estación-Preciario** | No se permite registrar una combinación duplicada de `PARTIDA PQT` + `ESTACIÓN` + `TIPO PRECIARIO` + `MÓDULO` activa. | ✅ Validado. |
| **`RN-FIJ-052`** | **Restricción de Borrado por Uso en Obras** | Se prohíbe la eliminación de una relación de partida paquetizada si está vinculada a un Itemplan en estado `EN OBRA` o `PRE_LIQUIDADO`. | ✅ Validado. |

---

## 5. Mensajería del Sistema

- **Mensaje de Éxito al Guardar:** `MSG-SUC-051`  
  *Texto oficial:* *"La relación de partida paquetizada por estación se ha registrado correctamente."*
- **Mensaje de Éxito al Eliminar:** `MSG-SUC-052`  
  *Texto oficial:* *"La partida paquetizada por estación ha sido eliminada del catálogo."*
- **Mensaje de Error por Duplicado:** `MSG-ERR-051`  
  *Texto oficial:* *"La combinación de Partida PQT, Estación y Tipo Preciario ya se encuentra registrada."*
- **Mensaje de Error por Eliminación Bloqueada:** `MSG-ERR-052`  
  *Texto oficial:* *"No se puede eliminar la partida paquetizada porque se encuentra en uso por obras activas."*

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Referencia 01 (Pantalla Principal):** Grilla de consulta con 7 columnas, botones `[CONSULTAR]` y `[NUEVO]`.
- **Referencia 02 (Modal de Registro Vacio):** Modal con dropdowns de Partida PQT, Tipo Preciario, Estación y Radio Group de Módulos.
- **Referencia 03 (Modal con Datos Seleccionados):** Selección de `PQT-0001 | DISEÑO FO`, Tipo Preciario `CELADOR`, Estación `FO` y Módulo `DISEÑO`.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
Característica: Mantenimiento de Relación de Partidas Paquetizadas por Estación y Tipo Preciario
  Como Gestor de Ingeniería / Administrador de Preciarios
  Quiero registrar, editar, consultar y eliminar las relaciones entre Partidas PQT, Estación y Tipo Preciario
  Para asegurar la valorización y asignación automática de partidas en el módulo de obras paquetizadas

  @smoke @happy_path
  Escenario: Registro exitoso de una nueva relación Partida Paquetizada x Estación
    Dado que el gestor se encuentra en la pantalla "Partidas Paquetizadas x Estación"
    Y hace clic en el botón "NUEVO"
    Y en el modal selecciona la Partida PQT "PQT-0001 | DISEÑO FO"
    Y selecciona el Tipo Preciario "CELADOR" y Estación "FO"
    Y marca el módulo de aplicación "DISEÑO"
    Cuando hace clic en el botón "Aceptar"
    Entonces el sistema valida que no exista un registro duplicado
    Y guarda la relación exitosamente
    Y muestra el mensaje "MSG-SUC-051"
    Y la grilla de resultados refleja la nueva partida agregada

  @validation @negative
  Escenario: Rechazo de registro duplicado de partida paquetizada por estación
    Dado que el gestor abre el modal de registro de partida paquetizada
    Y selecciona una combinación de Partida "PQT-0001", Estación "FO" y Preciario "CELADOR" ya existente
    Cuando hace clic en el botón "Aceptar"
    Entonces el sistema bloquea el guardado
    Y muestra el mensaje de error "MSG-ERR-051"

  @validation @negative
  Escenario: Restricción de eliminación de partida paquetizada en uso por obras
    Dado que el gestor hace clic en el botón "Eliminar" en una partida vinculada a obras en estado "EN OBRA"
    Y confirma la acción en el modal de eliminación
    Cuando el sistema procesa la solicitud
    Entonces el borrado es denegado
    Y muestra el mensaje de error "MSG-ERR-052"

  @happy_path
  Escenario: Filtrado en vivo de partidas paquetizadas en grilla
    Dado que la grilla contiene 50 registros de partidas paquetizadas
    Cuando el gestor ingresa el texto "DISEÑO COAXIAL" en el campo "Buscar registros..."
    Entonces la grilla se filtra reactivamente mostrando únicamente las partidas coincidentes
```
