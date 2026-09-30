---
flow_id: "FLUJO-HUB-008"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Firma Digital"
title: "Firma Digital Capex y O&M"
route: "getBandejaPdtActa"
applicable_business_rules:
  - RN-FIJ-011
  - RN-FIJ-012
  - RN-FIJ-013
participants:
  - "Jefe EECC (Contrata)"
  - "Supervisor CAPEX / Jefe de Obra"
  - "Jefe TDP / Gerente"
  - "Sistema PlanObra HubLean"
parent_flow: "../firma_digital_pdt_acta.md"
child_flows: []

child_stories:
  - "HU-FIJ-080"
---

# Especificación de Flujo de Proceso: Firma Digital Capex y O&M (OiM)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, certificación y control operacional del módulo Firma Digital Capex y O&M/OiM (`getBandejaPdtActa`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de certificación multinivel (Jefe EECC, Supervisor, Jefe TDP y Gerente) en las plataformas **Fija** y **+Despliegue (Transporte/Móvil)**.

### 1.2 Alcance y Seleccionador de Plataforma (`cmbSistema`)
Aplica a los procesos de certificación de obras y emergencias en la plataforma HubLean, desde la consulta física de registros en la vista `v_bandeja_pdt_acta.php` hasta la ejecución de transacciones en el controlador `C_bandeja_pdt_acta.php`.

La consola exige seleccionar la **Plataforma Objetivo (`cmbSistema`)** antes de filtrar registros:

1. **Plataforma FIJA (`cmbSistema = 1`)**:
   - Consulta el esquema de base de datos de Fija (`db_fija`).
   - Mapea roles y permisos asignados al dominio Fija (`$this->session->userdata('array_rol')`).
2. **Plataforma +DESPLIEGUE / MÓVIL (`cmbSistema = 2`)**:
   - Consulta el esquema de base de datos de Transporte/Móvil (`$this->transporte_db`).
   - Mapea roles y permisos asignados al dominio +Despliegue (`$this->userData['array_rol_transporte']`).

Adicionalmente, la pantalla se organiza en **2 pestañas de especialización**:
- **Pestaña Obras CAPEX (`#capex` / Grilla `#tbPdtActa`)**: Firmas multinivel de inversión CAPEX.
- **Pestaña O&M / OiM (`#oim` / Grilla `#tbPdtActaOiM`)**: Firmas de mantenimiento y emergencias (Cortes, Robos, Siniestros).

### 1.3 Actores y Flujo de Trabajo según Perfil Operativo (RACI)

| Perfil de Usuario | Rol RACI | Función y Responsabilidad en el Proceso de Firma |
| :--- | :--- | :--- |
| **Jefe EECC (Contrata - Rol 3)** | Responsable (R) | **Nivel 1 (Prioritario):** Obras con `flg_jefe_eecc = 1`. Valida la ejecución física en campo y firma la conformidad de la EECC. Avanza la obra a `PENDIENTE SUPERVISOR`. |
| **Supervisor CAPEX / Jefe de Obra (Rol 4)** | Responsable (R) / Aprobador (A) | **Nivel 2 (Técnico):** Previsualiza expediente PDF y evidencias fotográficas AWS S3 (`modalEvidenciaAws`). Valida calidad de obra y aprueba técnicamente. Avanza a `PENDIENTE GERENTE`. |
| **Jefe TDP / Gerente (Rol 5/6)** | Aprobador (A) | **Nivel 3 (Económico/Cierre):** Emite la certificación final de la obra. El sistema actualiza el estado a `FIRMADO / CERTIFICADO`, genera la liquidación en SAP/SIROPE e inscribe auditoría. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida credenciales, estampa la firma holográfica en el PDF y registra marcas de tiempo en `log_valida_firma`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Bucle de Firmantes Multinivel (CAPEX y O&M)
```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Consola de Firma Digital CAPEX (/getBandejaPdtActa - Permiso 185)"] --> act_init["Seleccionar Plataforma Objetivo (cmbSistema = 1: FIJA / cmbSistema = 2: +DESPLIEGUE)"]
    
    act_init --> act_load["Consultar Obras Pendientes de Firma en Grilla #tbPdtActa / #tbPdtActaOiM"]
    
    act_load --> gw_loop{"❓ ¿Bucle de Firmantes: Evaluar Nivel de Firma Actual de la Obra?"}
    
    gw_loop -- "Nivel 1: Pendiente Jefe EECC (flg_jefe_eecc = 1)" --> node_eecc["Jefe EECC (Rol 3): Previsualizar Acta en #modalEvidenciaAws y Firmar Conformidad"]
    gw_loop -- "Nivel 2: Pendiente Supervisor CAPEX" --> node_super["Supervisor CAPEX (Rol 4): Validar Expediente Fotográfico S3 y Estampar Firma Técnica"]
    gw_loop -- "Nivel 3: Pendiente Jefe TDP / Gerente" --> node_gerente["Jefe TDP / Gerente (Rol 5/6): Certificar Acta y Autorizar Liquidación Económica"]
    
    node_eecc --> gw_dec_eecc{"❓ ¿Jefe EECC Aprueba la Ejecución Física?"}
    gw_dec_eecc -- "Sí: Aprueba" --> act_app_eecc["Avanzar Estado a PENDIENTE SUPERVISOR y Registrar Evento en log_valida_firma"]
    gw_dec_eecc -- "No: Rechaza" --> act_rej_eecc["Devolver a PENDIENTE INSPECCION y Notificar Motivo de Observación"]

    
    act_app_eecc --> gw_loop
    
    node_super --> gw_dec_super{"❓ ¿Supervisor CAPEX Aprueba la Calidad Técnica?"}
    gw_dec_super -- "Sí: Aprueba" --> act_app_super["Avanzar Estado a PENDIENTE GERENTE y Registrar Evento en log_valida_firma"]
    gw_dec_super -- "No: Rechaza" --> act_rej_super["Devolver a PENDIENTE EECC / INSPECCION e Inscribir Quiebre Técnico"]
    
    act_app_super --> gw_loop
    
    node_gerente --> gw_dec_gerente{"❓ ¿Gerente / Jefe TDP Emite Certificación Final?"}
    gw_dec_gerente -- "Sí: Certifica" --> act_cert_gerente["Registrar Firma Manuscrita en Documento PDF, Actualizar Estado a FIRMADO / CERTIFICADO y Disparar Liquidación SAP/SIROPE"]
    gw_dec_gerente -- "No: Observa" --> act_rej_gerente["Devolver Obra a PENDIENTE SUPERVISOR con Comentario de Reversión"]

    
    act_cert_gerente --> end_cert["🟢 Fin: Obra CAPEX Certificada y Liquidada Exitosamente"]
    act_rej_eecc --> end_rej["🔴 Fin: Obra Observada y Devuelta a Corrección"]
    act_rej_super --> end_rej
    act_rej_gerente --> gw_loop
```


## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `cmbSistema` | Desplegable de Selección (Select2) | Plataforma / Sistema | **Selector Crítico:** Alterna la consulta entre `Plataforma FIJA` (`db_fija`) y `Plataforma +DESPLIEGUE` (`db_transporte`). |
| `#capex-tab` | Pestaña Nav-Tab | Obras CAPEX | Muestra la grilla `#tbPdtActa` para obras de inversión CAPEX. |
| `#oim-tab` | Pestaña Nav-Tab | O&M / OiM | Muestra la grilla `#tbPdtActaOiM` para atención de robos, siniestros y emergencias. |
| `#tbPdtActa` | Grilla DataTables | Obras Pendientes CAPEX | Muestra obras CAPEX sujetas a validación prioritaria de Jefe EECC y Supervisión. |
| `#tbPdtActaOiM` | Grilla DataTables | Obras Pendientes O&M / OiM | Muestra obras de mantenimiento preventivo/correctivo y emergencias O&M. |
| `cmbSubProyecto` | Desplegable (Select2) | SubProyecto | Filtra actas por subproyecto específico de Fija o +Despliegue. |
| `cmbEstadoFirma` | Desplegable (Select2) | Estado Firma | Filtra por nivel (`Pendiente EECC`, `Pendiente Supervisor`, `Pendiente Gerente`). |
| `txtItemplan` | Campo de Entrada | Itemplan | Búsqueda directa por código único de obra. |
| `btnFiltro` | Botón de Acción | Filtrar | Ejecuta la consulta server-side filtrando por plataforma `cmbSistema`. |
| `modalEvidenciaAws` | Formulario Modal | Evidencias Fotográficas AWS | Modal para previsualizar fotografías cargadas en S3 y expediente PDF. |

### 3.2 Campos y Datos de Negocio (Grillas Físicas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `itemplan` | ITEMPLAN | Alfanumérico | Código único de la obra o siniestro O&M. |
| `subproyecto` | SUBPROYECTO | Texto | Subproyecto asociado a la obra. |
| `eecc` | EECC | Texto | Empresa Colaboradora (Contrata) asignada a la obra. |
| `estado_firma` | ESTADO FIRMA | Texto | Estado actual de la firma (`Pendiente EECC`, `Pendiente Supervisor`, `Certificado`). |
| `flg_jefe_eecc` | REQUIERE EECC | Indicador (0/1) | Define si la obra exige firma prioritaria del Jefe EECC (`1`) o pasa directo a supervisión (`0`). |
| `acciones` | ACCIONES | UI Controls | Botones para `Firmar Conformidad`, `Rechazar Acta` y `Ver Evidencias AWS`. |

---

## 4. Puntos de Integración Asíncrona

- **Switching de Plataforma (`cmbSistema`):** Ruteo dinámico de consultas SQL hacia la base de datos `db_fija` o `db_transporte` según la selección del usuario.
- **Validación de Firma Prioritaria EECC:** Verificación de rol y estado de firma antes de habilitar los botones de aprobación para Supervisión o Gerencia.
- **Trazabilidad y Audit Trail:** Registro automático en `log_valida_firma` almacenando el ID de usuario, rol, timestamp e IP.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-011` | Selección Mandatoria de Plataforma | Exige seleccionar `cmbSistema` (FIJA / +DESPLIEGUE) para cargar el contexto de permisos y base de datos correspondiente. | NULO | PLATAFORMA CARGADA |
| `RN-FIJ-012` | Firma Prioritaria Jefe EECC | Si `flg_jefe_eecc = 1`, la obra debe ser firmada primero por el Jefe EECC (Rol 3) antes de habilitar la firma de Supervisión. | PENDIENTE EECC | PENDIENTE SUPERVISOR |
| `RN-FIJ-013` | Certificación Multinivel | Exige aprobación técnica de Supervisión (Rol 4) previa a la certificación gerencial (Rol 5/6) para liquidación económica. | PENDIENTE SUPERVISOR | FIRMADO / CERTIFICADO |
| `RN-FIJ-014` | Reversión por Obra Observada | El rechazo del acta devuelve la obra al estado `PENDIENTE INSPECCION` e inscribe el motivo de quiebre seleccionado. | CUALQUIER ESTADO | PENDIENTE INSPECCION |


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-080`**: Consola de Firma Digital CAPEX y Bucle Multinivel (Estado: Draft)
