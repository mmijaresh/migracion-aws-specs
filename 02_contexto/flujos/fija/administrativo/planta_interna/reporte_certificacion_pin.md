---

flow_id: "FL-FIJ-ADM-036"

name: "Flujo de Reporte Certificacion Pin"

domain: fija

application: Plan Obra 2.0 / HubLean

version: "1.0.0"

status: "APROBADO"

permission_db_id: 1035

route: "/bandejaCertificacion"

controller: "controllers/cf_plantainterna/c_bandeja_certificacion.php"

view: "views/vf_plantaInterna/V_bandeja_certificacion.php"

---



# Flujo de Reporte Certificacion Pin



> **Identificador del Flujo:** `FL-FIJ-ADM-036`  

> **Categoría / Sección:** `Administrativo Planta Interna`  

> **Dominio de Negocio:** `fija`  

> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  

> **Controlador PHP Real:** `controllers/cf_plantainterna/c_bandeja_certificacion.php`  

> **Vista Principal HTML:** `views/vf_plantaInterna/V_bandeja_certificacion.php`  



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Gestión operativa y control administrativo del subflujo Reporte Certificacion Pin en el sistema de Red Fija. Garantiza la trazabilidad transaccional, el cumplimiento de las reglas de negocio `RN-FIJ-001` a `RN-FIJ-020` y la consistencia con las bases de datos operacionales de Plan Obra 2.0.



### 1.2 Alcance

Aplica a los analistas de gestión administrativa de Red Fija, supervisores de operaciones, administradores de finanzas y contratos, Empresas Colaboradoras (EECC) y módulos de soporte de Plan Obra 2.0.



---



## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)



### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)



```mermaid
flowchart TD

    subgraph sub_admin ["Actor: Gestor Administrativo / Analista de Red Fija"]

        start_node["🟢 Inicio: Consultar Consola de Reporte Certificacion Pin"]

        act_nav["📋 Cargar Consola Administrativa /bandejaCertificacion"]

        act_input["📝 Registrar y Filtrar Parámetros de Control"]

        gw_validar{"❓ ¿Parámetros Validados Correctamente?"}

        act_confirmar["✅ Confirmar Operación y Registrar Cambio"]

    end



    subgraph sub_backend ["Actor: Plataforma Plan Obra 2.0"]

        act_validate_be["⚙️ Validar Permisos y Duplicidad de Registros"]

        act_save_db["💾 Registrar Transacción en Base de Datos"]

        act_resp_ok["🟢 Notificar Registro Correcto"]

        act_resp_err["🔴 Observar Parámetro Inválido"]

    end



    start_node --> act_nav

    act_nav --> act_input

    act_input --> gw_validar

    gw_validar -- "Sí" --> act_confirmar

    gw_validar -- "No" --> act_input



    act_confirmar --> act_validate_be

    act_validate_be --> act_save_db

    act_save_db --> act_resp_ok



    act_validate_be -- "Rechazo por Validación" --> act_resp_err

    act_resp_err --> act_input
```



### 2.2 Diagrama de Secuencia E2E (SequenceDiagram Nativo Mermaid)



```mermaid
sequenceDiagram

    autonumber

    actor Admin as Gestor Administrativo

    participant Interface as Consola Administrativa (Reporte Certificacion Pin)

    participant Core as Núcleo Orquestador Plan Obra 2.0

    participant Storage as Repositorio Base de Datos



    Admin->>Interface: 1. Selecciona opción Reporte Certificacion Pin en menú (bandejaCertificacion)

    Interface->>Core: 2. Consultar registros y parámetros vigentes

    Core->>Storage: 3. Ejecutar lectura de datos operacionales

    Storage-->>Core: 4. Retornar dataset configurado

    Core-->>Interface: 5. Desplegar formulario y grilla de control

    Admin->>Interface: 6. Registra modificaciones o autorizaciones y guarda

    Interface->>Core: 7. Enviar solicitud de procesamiento administrativo

    Core->>Storage: 8. Persistir inserción o cambio lógico en base de datos

    Storage-->>Core: 9. Confirmación de actualización completada

    Core-->>Interface: 10. Confirmar resultado exitoso

    Interface-->>Admin: 11. Actualizar vista y notificar conformidad
```



---



## 3. Matriz de Roles y Responsabilidades (RACI)



| Rol / Actor | Función Principal | R | A | C | I |

| :--- | :--- | :---: | :---: | :---: | :---: |

| **Gestor Administrativo** | Registro, control y aprobación de transacciones operativas | **R** | **A** | C | I |

| **Analista de Red Fija** | Control de calidad, auditoría y seguimiento presupuestal | C | A | **R** | I |

| **Empresa Colaboradora (EECC)** | Consulta de estados, avances y partidas aplicables | I | I | C | **R** |

| **Plataforma Plan Obra 2.0** | Orquestación, validación de negocio y persistencia DB | **R** | **A** | I | I |



---







### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4. Catálogo de Componentes de Interfaz y Endpoints REST/Petición Asíncrona



#



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4.1 Componentes de Interfaz UI

- **Consola de Control:** Formulario estructurado con controles de selección, filtros y tabla DataTables.

- **Acciones Operativas:** Botones de Registro, Aprobación, Edición, Cambio de Estado y Exportación Multiformato.



#



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4.2 Endpoints Operativos Backend

- `GET /bandejaCertificacion`: Carga de consola y consulta de registros (`id_permiso: 1035`).

- `POST /bandejaCertificacion`: Procesamiento y persistencia de transacciones administrativas.



---



## 5. Reglas de Negocio, Validaciones y Contratos de Datos



- **RN-FIJ-001 (Control de Acceso por Perfil):** Requiere autenticación activa y validación de `id_permiso: 1035` en la matriz RBAC.

- **RN-FIJ-002 (Integridad Referencial de Obras):** Prohibida la modificación física de registros asociados a Obras / Itemplans en curso.

- **RN-FIJ-003 (Auditoría Transaccional):** Se almacena registro de id_usuario, timestamp e IP en cada cambio de estado administrativo.





#



### 8.1 Estructura de Campos Exportados (CSV / Excel)

| Nº | Columna | Descripción de Negocio | Tipo de Dato | Ejemplo |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | Código identificador único del Itemplan u obra | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `nombre_plan` | Nombre descriptivo del proyecto u obra | Texto | `AMPLIACION FO ZONAL LIMA` |
| 3 | `zonal` | Zonal geográfica asociada a la obra | Texto | `LIMA` |
| 4 | `empresa_colab` | Nombre de la Empresa Colaboradora (EECC) | Texto | `CAM PERU S.A.` |
| 5 | `estado_plan` | Estado operativo actual en el ciclo de vida | Texto | `EN OBRA` |
| 6 | `monto_mo` | Valorización acumulada de Mano de Obra (S/) | Decimal | `15420.50` |
| 7 | `monto_mat` | Costo contabilizado de Materiales (S/) | Decimal | `8350.00` |
| 8 | `fecha_registro` | Fecha y hora del registro transaccional | Timestamp | `2026-09-30 18:00:00` |

## 4.3 Estructura de Campos Exportados

| Columna | Descripción de Campo de Negocio | Tipo de Dato | Origen DB |

|:---|:---|:---|:---|

| `Itemplan` | Código único identificador de la obra | `VARCHAR(13)` | `planobra.itemplan` |

| `Subproyecto` | Nombre del subproyecto asociado | `VARCHAR(100)` | `subproyecto.subProyectoDesc` |

| `Monto_PO` | Valor económico valorizado en Soles | `DECIMAL(12,2)` | `planobra_po.costo_total` |

| `Estado` | Estado operacional en el flujo administrativo | `VARCHAR(30)` | `planobra.estado` |

