---
flow_id: "FLUJO-FIJ-PORCENTAJE-OC"
name: "Flujo Oficial de Negocio: Mantenimiento de Porcentaje de Tolerancia de OC / Mano de Obra"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-091"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "Porcentaje/main"
  permission_db_id: 438
  controller: "controllers/cf_hublean_mantenimiento/C_mant_porcentaje_mo.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-048"
---

# Flujo Oficial de Negocio: Mantenimiento de Porcentaje de Tolerancia de OC / Mano de Obra (`Porcentaje/main`)

> **Identificador del Flujo:** `FLUJO-FIJ-PORCENTAJE-OC`  
> **Propósito:** Gobernar el umbral porcentual máximo de tolerancia de variación de costos en solicitudes de Orden de Compra (OC) y Mano de Obra (MO) para Red Fija y Transporte/Móvil, derivando desviaciones a quiebre presupuestal.  
> **Ruta Legacy de Acceso:** `Porcentaje/main` (Permiso DB: 438 - Porcentaje de OC)  
> **Dominio:** Red Fija / Mantenimiento Presupuestal (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Gobernar el umbral porcentual máximo de tolerancia de variación de costos en solicitudes de Orden de Compra (OC) y Mano de Obra (MO) para los segmentos de Red Fija y Transporte/Móvil, garantizando que las solicitudes que superen el límite configurado se desvíen automáticamente al circuito de quiebre presupuestal para revisión y aprobación de GETEC / Finanzas.

### 1.2 Alcance
Aplica a la consulta, ajuste decimal y actualización de porcentajes de tolerancia para Red Fija y Transporte desde la consola `Porcentaje/main`, con validación de rangos admisibles (0.00% a 100.00%) y auditoría delta.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Analista Finanzas / GETEC | Gestor de Obra | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Configuración del Porcentaje de Tolerancia MO** | **A / R** | I | **S** |
| **2. Consulta de Parámetros por Segmento (Fija / Transporte)** | **A / R** | I | **R** |
| **3. Evaluación Transaccional de Variación de Costo OC** | I | I | **A / R** |
| **4. Desvío Automático a Quiebre Presupuestal (> Umbral)** | I | **R** | **A / R** |
| **5. Aprobación Expresa de Exceso por GETEC** | **A / R** | I | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `438` (Porcentaje de OC) asignado en su rol RBAC.
* **Segmentación de Red:** Identificación de segmento operativo (Red Fija o Transporte).

### 2.2 Catálogos de Dominio
* **Catálogo de Segmentos Operacionales:**
  - `Red Fija (isTransporte = false)`
  - `Transporte / Móvil (isTransporte = true)`
* **Catálogo de Estados Operacionales:**
  - `ACTIVO [1]`
  - `INACTIVO [0]`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Configuración de Porcentajes de Tolerancia
1. **Acceso a la Consola:** El usuario accede a través de la ruta `Porcentaje/main` con Permiso DB `438`.
2. **Carga de Parámetros Vigentes:** El sistema despliega las grillas de configuración de porcentajes para Red Fija (`tblPorcentajeFija`) y Transporte (`tblPorcentajeMovil`).
3. **Apertura de Modal de Edición:** El operador selecciona el parámetro a modificar y abre el modal `#mdlPorcentaje`.
4. **Ingreso y Validación Numérica:** Ingresa el nuevo valor porcentual (`txtPorcentaje`), asegurando que se encuentre dentro del rango válido de 0.00% a 100.00% (`RN-FIJ-048`).
5. **Persistencia y Auditoría:** El sistema valida los datos, actualiza la configuración en la base de datos, registra la traza de auditoría delta (`RN-GLO-002`) y actualiza la consola.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_finanzas ["Actor: Analista de Finanzas / GETEC"]
        A(["🟢 Inicio: Consola de Porcentaje de Tolerancia OC"]) --> act_cargar["📋 Consulta de Porcentajes Vigentes<br>(Red Fija / Transporte)"]
        act_cargar --> act_abrir_modal["✏️ Selección de Registro y Apertura Modal Edición"]
        act_abrir_modal --> act_ingreso["📝 Ingreso de Nuevo Porcentaje Decimal<br>(Rango 0.00% a 100.00%)"]
        act_ingreso --> act_guardar["💾 Confirmar Guardado (#btnSave)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Orquestación)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 438"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_list["📊 Carga de Grilla de Configuraciones"]
        proc_list --> act_abrir_modal

        act_guardar --> val_rango{"❓ ¿Porcentaje en Rango 0% a 100%?"}
        val_rango -- "Inválido" --> err_val["⚠️ Alerta: Valor fuera de rango permitido"]
        err_val --> act_ingreso
        val_rango -- "Válido" --> proc_save["💾 Actualizar Parámetro en Catálogo Maestro"]
        proc_save --> ok_save["✅ Confirmación: Se guardó correctamente"]
        ok_save --> proc_audit["📝 Registro de Auditoría Transaccional"]
    end

    subgraph sub_downstream ["Impacto Referencial en Cotización de Obras"]
        proc_audit --> eval_solicitud{"⚙️ Evaluación Variación MO > Porcentaje"}
        eval_solicitud -- "Excede Umbral" --> st_quiebre["🏷️ Estado: Quiebre Presupuestal"]
        eval_solicitud -- "Dentro del Umbral" --> st_ok["🏷️ Aprobación Directa de OC"]
        st_quiebre & st_ok --> F(["🔴 Fin de Operación"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Analista de Finanzas / GETEC
    participant UI as Consola Web (v_mant_porcentaje_mo)
    participant CTRL as Controlador C_mant_porcentaje_mo
    participant MDL as Modelo de Parámetros Presupuestales
    participant DB as Base de Datos Aurora

    U->>UI: 1. Navega a Porcentaje/main
    UI->>CTRL: 2. Petición de carga inicial de parámetros
    CTRL->>CTRL: 3. Valida Permiso DB 438 asignado
    alt Sin Permiso RBAC 438
        CTRL-->>UI: Bloqueo y redirección a login
    else Con Permiso RBAC 438
        CTRL-->>UI: Renderiza vista de porcentajes de tolerancia
    end

    UI->>CTRL: 4. Solicitar datos de configuración por segmento
    CTRL->>MDL: 5. Consultar porcentajes activos
    MDL->>DB: 6. Consulta de parámetros vigentes
    DB-->>MDL: 7. Valores de tolerancia registrados
    MDL-->>CTRL: 8. Dataset de configuración
    CTRL-->>UI: 9. Desplegar valores en grillas Fija y Móvil

    U->>UI: 10. Abre modal, ingresa porcentaje y pulsa Guardar
    UI->>CTRL: 11. Solicitar actualización de porcentaje de tolerancia
    CTRL->>CTRL: 12. Validar rango numérico admisible (0% a 100%)
    alt Valor fuera de rango
        CTRL-->>UI: Notifica mensaje de error de validación
    else Rango Conforme
        CTRL->>MDL: 13. Persistir nuevo valor porcentual
        MDL->>DB: 14. Guardar parámetro actualizado
        DB-->>MDL: 15. Confirmación de guardado
        MDL-->>CTRL: 16. Transacción completada con éxito
        CTRL-->>UI: 17. Notificación de éxito y actualización en pantalla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `tblPorcentajeFija` | Grilla Datatable | Parámetros Red Fija | Despliega y filtra porcentajes de tolerancia para Red Fija. |
| `tblPorcentajeMovil` | Grilla Datatable | Parámetros Transporte | Despliega y filtra porcentajes de tolerancia para Transporte/Móvil. |
| `#mdlPorcentaje` | Ventana Modal | Diálogo Emergente | Contenedor emergente para modificar el umbral porcentual. |
| `txtPorcentaje` | Entrada Numérica | Rango 0.00% a 100.00% | Inserción del porcentaje decimal de tolerancia de Mano de Obra. |
| `#btnSave` | Botón de Acción | Disparador de Guardado | Valida rango numérico y ejecuta la persistencia del parámetro. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado sin Permiso DB 438 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a inicio de sesión | Redirección automática a Login (`redirect('login')`) |
| Porcentaje fuera del rango permitido | `MSG-FIJ-002` | `Out of Range Limit` | Gestión Presupuestal / Finanzas | Bloqueo preventivo en modal | "Porcentaje fuera del rango permitido (0% - 100%)" |
| Fallo al guardar en base de datos | `MSG-FIJ-003` | `Database Error` | Gestión Presupuestal / Finanzas | Interrupción transaccional y alerta | "Hubo un error al guardar el porcentaje" |
| Sesión de usuario expirada | `MSG-FIJ-004` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 438 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Auditoría Delta de Parámetros | Todo cambio de porcentaje registra usuario, fecha y valor previo. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-048` | Tolerancia de Variación de Costos de OC | Fija el umbral porcentual máximo de variación admisible en solicitudes de OC. | SOLICITADO | VALIDADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Configuración de Porcentaje de Tolerancia y Umbrales OC [HU-FIJ-091]
* **Propósito Operativo:** Administrar, consultar y mantener los umbrales porcentuales de tolerancia de variación de costos en solicitudes de Orden de Compra y Mano de Obra para los segmentos de Red Fija y Transporte, asegurando que las desviaciones presupuestales sean derivadas a revisión de quiebres.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `438`. Selección de segmento operativo (Fija o Transporte), identificador de parámetro y valor porcentual decimal (`txtPorcentaje`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `438` para acceso y modificación (`RN-GLO-001`).
  - Validación de rango numérico admisible entre 0.00% y 100.00% (`RN-FIJ-048`).
  - Actualización transaccional del parámetro en base de datos.
  - Registro de auditoría delta inmutable con usuario y fecha (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Parámetro de tolerancia actualizado, gobernando la aprobación directa de solicitudes de OC o su derivación a la bandeja de quiebres presupuestales.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_hublean_mantenimiento/C_mant_porcentaje_mo.php` (`index`, `getDataPageSettings`, `save`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este umbral es evaluado directamente por el motor de validación de Órdenes de Compra en PlanObra y Sisego, determinando si una orden se aprueba automáticamente o se bloquea por quiebre financiero.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el analista cuenta con Permiso DB `438`, *cuando* ingresa un porcentaje de 15.00% y pulsa Guardar, *entonces* el sistema actualiza el registro, inscribe la auditoría y confirma que se guardó correctamente.
* **Escenario de Excepción / Bloqueo:** *Dado que* el usuario ingresa un porcentaje superior al 100% o menor a 0%, *cuando* presiona Guardar, *entonces* el sistema bloquea la persistencia y emite la alerta de valor fuera de rango sin modificar la base de datos.
