---

flow_id: "FLUJO-FIJ-PORCENTAJE-OC"

name: "Flujo Oficial de Mantenimiento de Porcentaje de Tolerancia de OC / Mano de Obra"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-FIJ-025"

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

  - "RN-FIJ-001"

  - "RN-FIJ-048"

---



# Flujo Oficial de Mantenimiento de Porcentaje de Tolerancia de OC / Mano de Obra (`Porcentaje/main`)



> **Identificador del Flujo:** `FLUJO-FIJ-PORCENTAJE-OC`  

> **Propósito:** Gobernar el umbral porcentual máximo de tolerancia de variación de costos en solicitudes de Orden de Compra (OC) y Mano de Obra (MO) para Red Fija y Transporte/Móvil, derivando desviaciones a quiebre presupuestal.  

> **Ruta Legacy de Acceso:** `Porcentaje/main` (Permiso DB: 438 - Porcentaje de OC, Módulo Padre 426: Mantenimiento)  

> **Dominio:** Fija / Transporte (Multidominio)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Gobernar el umbral porcentual máximo de tolerancia de variación de costos en solicitudes de Orden de Compra (OC) y Mano de Obra (MO) para los segmentos de Red Fija y Transporte/Móvil, garantizando que las solicitudes que superen el límite configurado se desvíen automáticamente al circuito de quiebre presupuestal para revisión y aprobación de GETEC / Finanzas.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Analista Finanzas / GETEC | Gestor de Obra | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Configuración del Porcentaje de Tolerancia MO** | **A / R** | I | **S** |
| **2. Consulta de Parámetros por Segmento (Fija / Transporte)** | **A / R** | I | **R** |
| **3. Evaluación Transaccional de Variación de Costo OC** | I | I | **A / R** |
| **4. Desvío Automático a Quiebre Presupuestal (> Umbral)** | I | **R** | **A / R** |
| **5. Aprobación Expresa de Exceso por GETEC** | **A / R** | I | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_finanzas ["Actor: Analista de Finanzas / GETEC"]

        A(["🟢 Inicio: Consola de Porcentaje de Tolerancia OC"]) --> act_cargar["📋 Consulta de Porcentajes Vigentes<br>(Red Fija / Transporte)"]

        act_cargar --> act_abrir_modal["✏️ Selección de Registro y Apertura Modal Edición"]

        act_abrir_modal --> act_ingreso["📝 Ingreso de Nuevo Porcentaje Decimal<br>(Rango 0.00% a 100.00%)"]

        act_ingreso --> act_guardar["💾 Confirmar Guardado (btnSave)"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Orquestación)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 438"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección a Login"]

        val_rbac -- "Autorizado" --> proc_list["📊 Carga Grilla Datatables<br>(getDataPageSettings)"]

        proc_list --> act_abrir_modal



        act_guardar --> val_rango{"❓ Rango Numérico Válido:<br>0.00% <= Valor <= 100.00%"}

        val_rango -- "Inválido" --> err_val["⚠️ Alerta: Valor fuera de rango"]

        err_val --> act_ingreso

        val_rango -- "Válido" --> proc_save["💾 Actualizar page_settings<br>(savePorcentaje)"]

        proc_save -- "Fallo BD" --> err_bd["❌ Alerta: Hubo un error al guardar el porcentaje"]

        proc_save -- "Éxito BD" --> ok_save["✅ Confirmación: Se guardó correctamente"]

        ok_save --> proc_audit["📝 Auditoría Delta Inmutable (RN-GLO-002)"]

    end



    subgraph sub_downstream ["Impacto Referencial en Cotización de Obras"]

        proc_audit --> act_eval_oc["⚙️ Evaluador de Solicitudes OC:<br>¿Variación MO > Porcentaje Parametrizado?"]

        act_eval_oc -- "Excede Umbral" --> st_quiebre["🏷️ Estado: Quiebre Presupuestal"]

        act_eval_oc -- "Dentro del Umbral" --> st_ok["🏷️ Aprobación Directa OC"]

        st_quiebre & st_ok --> F(["🔴 Fin del Proceso"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Analista de Finanzas / GETEC

    participant UI as Consola Web (v_mant_porcentaje_mo)

    participant CTRL as Controlador C_mant_porcentaje_mo

    participant MDL as Modelo M_mant_porcentaje_mo

    participant DB as Base de Datos (page_settings)



    U->>UI: 1. Ingrese a ruta /Porcentaje/main

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 438 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso

        CTRL-->>UI: Redirige a /login

    else Con Permiso

        CTRL-->>UI: Renderiza vista v_mant_porcentaje_mo

    end



    UI->>CTRL: 4. Petición POST /Porcentaje/getDataPageSettings (isTransporte)

    CTRL->>MDL: 5. Invoca getAll(length, start, search, isTransporte)

    MDL->>DB: 6. Consulta registros de page_settings

    DB-->>MDL: 7. Retorna filas de configuración

    MDL-->>CTRL: 8. Dataset formateado

    CTRL-->>UI: 9. Responde JSON Datatables (tblPorcentajeFija / tblPorcentajeMovil)



    U->>UI: 10. Abre modal mdlPorcentaje, edita txtPorcentaje y hace clic en btnSave

    UI->>CTRL: 11. Petición POST /Porcentaje/save (id, valor, isTransporte)

    CTRL->>MDL: 12. Executa savePorcentaje(datos, isTransporte)

    MDL->>DB: 13. UPDATE page_settings SET percentage = valor WHERE id = id

    

    alt Error en BD

        DB-->>MDL: Retorna FALSO

        MDL-->>CTRL: Excepción ("Hubo un error al guardar el porcentaje")

        CTRL-->>UI: Responde JSON {error: EXIT_ERROR, msj: "Hubo un error..."}

        UI-->>U: Muestra alerta de error

    else Éxito en BD

        DB-->>MDL: Retorna VERDADERO

        MDL-->>CTRL: Confirmación de actualización

        CTRL-->>UI: Responde JSON {error: EXIT_SUCCESS, msj: "Se guardo correctamente."}

        UI-->>U: Notifica éxito y refresca grilla

    end

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `tblPorcentajeFija` | Grilla Datatable | Endpoint `/Porcentaje/getDataPageSettings` (`isTransporte = false`) | Visualización y filtrado de porcentajes de tolerancia para Red Fija |
| `tblPorcentajeMovil` | Grilla Datatable | Endpoint `/Porcentaje/getDataPageSettings` (`isTransporte = true`) | Visualización y filtrado de porcentajes de tolerancia para Transporte/Móvil |
| `mdlPorcentaje` | Modal de Edición | ID selector `mdlPorcentaje` | Ventana emergente modal para edición de umbrales |
| `txtPorcentaje` | Input Numérico | Insumo `valor` / Rango `0.00%` a `100.00%` | Inserción del porcentaje decimal de tolerancia de Mano de Obra |
| `btnSave` | Botón Transaccional | Endpoint `/Porcentaje/save` | Ejecuta el guardado transaccional del parámetro en base de datos |



---



## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| --- | `MSG-FIJ-001` | --- | --- | --- | --- |
|---|---|---|
| Usuario intenta ingresar sin Permiso DB 438 | `hasPermiso == 0` | Redirección forzada a la pantalla de autenticación | Redirección automática a Login (`redirect('login')`) |
| Fallo o interrupción de persistencia en BD | `EXIT_ERROR` / `Exception` | Interrupción del proceso de guardado y captura de excepción | `"Hubo un error al guardar el porcentaje"` |
| Formato o valor porcentual fuera de rango | `FILTER_VALIDATE_BOOLEAN` / Check UI | Validación preventiva de interfaz que detiene el envío AJAX | `"Porcentaje fuera del rango permitido (0% - 100%)"` |


## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-FIJ-048 - Tolerancia de Variación de Costos de OC:** Establece el límite porcentual de variación tolerable en solicitudes de OC sobre el costo base adjudicado de MO.

* **RN-GLO-001 - Autorización por Rol y Permiso RBAC:** Restringe la modificación de parámetros presupuestales a usuarios con Permiso DB 438.

* **RN-GLO-002 - Auditoría Delta Inmutable:** Exige el registro inmutable del usuario, fecha y valor previo ante cualquier actualización de parámetro.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado de Porcentajes de Tolerancia (Fija / Transporte)
* **Propósito Operativo:** Permitir la ejecución de la capacidad de consulta y filtrado de porcentajes de tolerancia (fija / transporte) dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros Datatables (`draw`, `start`, `length`, `search['value']`, `isTransporte`).
* **Lógica de Decisión y Reglas de Negocio:** Consulta en `page_settings` vía `M_mant_porcentaje_mo::getAll` discriminando por segmento `isTransporte` (Red Fija vs Transporte).
* **Resultado y Efecto de Negocio:** Listado paginado de configuraciones en `tblPorcentajeFija` o `tblPorcentajeMovil`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Actualización y Guardado de Porcentaje de Tolerancia
* **Propósito Operativo:** Permitir la ejecución de la capacidad de actualización y guardado de porcentaje de tolerancia dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificador `id`, valor decimal `valor` (`txtPorcentaje`) e indicador booleano `isTransporte`.
* **Lógica de Decisión y Reglas de Negocio:** Actualización transaccional en tabla `page_settings` mediante `M_mant_porcentaje_mo::savePorcentaje`, validando rangos admisibles y registrando traza de auditoría.
* **Resultado y Efecto de Negocio:** Confirmación al usuario (`"Se guardo correctamente."`), cierre de modal `mdlPorcentaje` y recarga de la grilla.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
