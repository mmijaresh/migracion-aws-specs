---
flow_id: "FLUJO-HUB-009"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Firma Digital"
title: "Firma Digital Opex (Con Selección de Plataforma y Jerarquía EECC)"
route: "getBandejaPdtActaOpex"
applicable_business_rules:
  - RN-FIJ-011
  - RN-FIJ-012
  - RN-FIJ-013
  - RN-FIJ-014
participants:
  - "Jefe EECC (Contrata)"
  - "Supervisor OPEX / Administrador de Mantenimiento"
  - "Jefe TDP / Gerente OPEX"
  - "Sistema PlanObra HubLean"
parent_flow: "../firma_digital_pdt_acta.md"
child_flows: []

child_stories:
  - "HU-FIJ-081"
---

# Especificación de Flujo de Proceso: Firma Digital Opex (Con Selección de Plataforma y Jerarquía EECC)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, certificación y control operacional del módulo Firma Digital Opex (`getBandejaPdtActaOpex`). Proporcionar visibilidad en tiempo real, trazabilidad de datos físicos y herramientas de certificación multinivel (Jefe EECC, Supervisor OPEX, Jefe TDP y Gerente OPEX) en las plataformas **Fija** y **+Despliegue (Transporte/Móvil)**.

### 1.2 Alcance y Seleccionador de Plataforma (`cmbSistema`)
Aplica a los procesos de certificación de obras y gastos operativos OPEX en la plataforma HubLean, desde la consulta física de registros en la vista `v_bandeja_pdt_acta_opex.php` hasta la ejecución de transacciones en el controlador `C_bandeja_pdt_acta_opex.php`.

La consola exige seleccionar la **Plataforma Objetivo (`cmbSistema`)** antes de realizar cualquier filtrado o firma:

1. **Plataforma FIJA OPEX (`cmbSistema = 1`)**:
   - Consulta las solicitudes OPEX en el esquema de Fija (`db_fija`).
   - Mapea roles y permisos de Fija (`$this->session->userdata('array_rol')`).
2. **Plataforma +DESPLIEGUE / MÓVIL OPEX (`cmbSistema = 2`)**:
   - Consulta las solicitudes OPEX en el esquema de Transporte/Móvil (`$this->transporte_db`).
   - Mapea roles y permisos de +Despliegue (`$this->userData['array_rol_transporte']`).

### 1.3 Actores y Flujo de Trabajo según Perfil Operativo (RACI)

| Perfil de Usuario | Rol RACI | Función y Responsabilidad en el Proceso de Firma OPEX |
| :--- | :--- | :--- |
| **Jefe EECC (Contrata - Rol 3)** | Responsable (R) | **Nivel 1 (Prioritario):** Obras OPEX con `flg_jefe_eecc = 1`. Otorga la conformidad de la contrata y avanza la solicitud a `PENDIENTE SUPERVISOR OPEX`. |
| **Supervisor OPEX / Mantenimiento (Rol 4)** | Responsable (R) / Aprobador (A) | **Nivel 2 (Técnico):** Inspecciona fotos registradas en S3 (`modalEvidenciaAws`). Valida la ejecución técnica del trabajo OPEX y aprueba. Avanza a `PENDIENTE GERENTE OPEX`. |
| **Jefe TDP / Gerente OPEX (Rol 5/6)** | Aprobador (A) | **Nivel 3 (Cierre Económico):** Otorga la certificación final OPEX. El sistema actualiza el estado a `FIRMADO / CERTIFICADO` e inscribe la liquidación en SAP / SIROPE. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida jerarquía de firmantes, estampa firma holográfica en PDF y registra marcas de tiempo en `log_valida_firma`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Firma Digital (OPEX)
```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Consola de Firma Digital OPEX (/getBandejaPdtActaOpex - Permiso 185)"] --> act_init["Seleccionar Plataforma Objetivo (cmbSistema = 1: FIJA OPEX / cmbSistema = 2: +DESPLIEGUE OPEX)"]
    
    act_init --> act_load["Consultar Solicitudes y Mantenimientos OPEX en Grilla #tbPdtActaOiM"]
    
    act_load --> gw_loop{"❓ ¿Bucle de Firmantes OPEX: Evaluar Nivel de Firma Actual de la Obra?"}
    
    gw_loop -- "Nivel 1: Pendiente Jefe EECC (flg_jefe_eecc = 1)" --> node_eecc["Jefe EECC (Rol 3): Previsualizar Expediente OPEX en #modalEvidenciaAws y Firmar Conformidad"]
    gw_loop -- "Nivel 2: Pendiente Supervisor OPEX" --> node_super["Supervisor OPEX (Rol 4): Validar Baremación y Ejecución Fotográfica S3 para Estampar Firma Técnica"]
    gw_loop -- "Nivel 3: Pendiente Jefe TDP / Gerente OPEX" --> node_gerente["Jefe TDP / Gerente OPEX (Rol 5/6): Certificar Solicitud OPEX y Autorizar Liquidación Económica"]
    
    node_eecc --> gw_dec_eecc{"❓ ¿Jefe EECC Aprueba la Conformidad de Ejecución OPEX?"}
    gw_dec_eecc -- "Sí: Aprueba" --> act_app_eecc["Avanzar Estado a PENDIENTE SUPERVISOR OPEX y Registrar Marca de Tiempo en log_valida_firma"]
    gw_dec_eecc -- "No: Rechaza" --> act_rej_eecc["Devolver Solicitud a PENDIENTE INSPECCION OPEX y Notificar Motivo de Observación"]

    act_app_eecc --> gw_loop
    
    node_super --> gw_dec_super{"❓ ¿Supervisor OPEX Validó Calidad Técnica y Fotografías S3?"}
    gw_dec_super -- "Sí: Aprueba" --> act_app_super["Avanzar Estado a PENDIENTE GERENTE OPEX y Registrar Evidencia en log_valida_firma"]
    gw_dec_super -- "No: Rechaza" --> act_rej_super["Devolver Solicitud a PENDIENTE EECC OPEX e Inscribir Quiebre Técnico"]
    
    act_app_super --> gw_loop
    
    node_gerente --> gw_dec_gerente{"❓ ¿Gerente OPEX Emite Certificación Final?"}
    gw_dec_gerente -- "Sí: Certifica" --> act_cert_gerente["Estampar Firma Holográfica en Documento PDF, Actualizar Estado a FIRMADO / CERTIFICADO y Disparar Liquidación SAP/SIROPE"]
    gw_dec_gerente -- "No: Observa" --> act_rej_gerente["Devolver Obra OPEX a PENDIENTE SUPERVISOR OPEX con Comentario de Reversión"]
    
    act_cert_gerente --> end_cert["🟢 Fin: Solicitud OPEX Certificada y Liquidada Exitosamente"]
    act_rej_eecc --> end_rej["🔴 Fin: Solicitud OPEX Observada y Devuelta a Corrección"]
    act_rej_super --> end_rej
    act_rej_gerente --> gw_loop
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `cmbSistema` | Desplegable de Selección (Select2) | Plataforma / Sistema | **Selector Crítico:** Alterna la consulta entre `Plataforma FIJA OPEX` (`db_fija`) y `Plataforma +DESPLIEGUE OPEX` (`db_transporte`). |
| `cmbSubProyecto` | Desplegable (Select2) | SubProyecto | Filtra actas OPEX por subproyecto específico de Fija o +Despliegue. |
| `cmbEstadoFirma` | Desplegable (Select2) | Estado Firma | Filtra por nivel (`Pendiente EECC`, `Pendiente Supervisor OPEX`, `Pendiente Gerente OPEX`). |
| `txtItemplan` | Campo de Entrada | Itemplan | Búsqueda directa por código único de obra OPEX. |
| `btnFiltro` | Botón de Acción | Filtrar | Ejecuta la consulta server-side filtrando por plataforma `cmbSistema`. |
| `modalEvidenciaAws` | Formulario Modal | Evidencias Fotográficas | Modal para visualizar fotos registradas en S3 (`tablaEvidenciaAwsMasDespliegue`). |

### 3.2 Campos y Datos de Negocio (Grillas Físicas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `itemplan` | ITEMPLAN | Alfanumérico | Código único de la obra o solicitud OPEX. |
| `subproyecto` | SUBPROYECTO | Texto | Subproyecto OPEX asociado. |
| `eecc` | EECC | Texto | Empresa Colaboradora (Contrata) responsable de la ejecución. |
| `estado_firma` | ESTADO FIRMA | Texto | Estado actual de la firma (`Pendiente EECC`, `Pendiente Supervisor`, `Certificado`). |
| `flg_jefe_eecc` | REQUIERE EECC | Indicador (0/1) | Define si la obra exige firma prioritaria del Jefe EECC (`1`) o pasa directo a supervisión (`0`). |
| `acciones` | ACCIONES | UI Controls | Botones para `Firmar Conformidad`, `Rechazar Acta` y `Ver Fotos S3 / ZIP`. |

---

## 4. Puntos de Integración Asíncrona

- **Switching de Plataforma OPEX (`cmbSistema`):** Ruteo dinámico de consultas SQL hacia `db_fija` o `db_transporte` según la plataforma seleccionada.
- **Validación de Firma Prioritaria EECC OPEX:** Verificación de rol y estado antes de habilitar los botones de aprobación para Supervisión o Gerencia.
- **Trazabilidad y Audit Trail:** Registro automático en `log_valida_firma` guardando el timestamp, ID de usuario, rol de firmante e IP.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-011` | Selección Mandatoria de Plataforma | Exige seleccionar `cmbSistema` (FIJA / +DESPLIEGUE) para cargar el contexto de permisos y base de datos OPEX correspondiente. | NULO | PLATAFORMA CARGADA |
| `RN-FIJ-012` | Firma Prioritaria Jefe EECC OPEX | Si `flg_jefe_eecc = 1`, la obra debe ser firmada primero por el Jefe EECC (Rol 3) antes de habilitar la firma de Supervisión OPEX. | PENDIENTE EECC | PENDIENTE SUPERVISOR OPEX |
| `RN-FIJ-013` | Certificación Multinivel OPEX | Exige aprobación técnica de Supervisión OPEX (Rol 4) previa a la certificación gerencial (Rol 5/6) para liquidación económica. | PENDIENTE SUPERVISOR OPEX | FIRMADO / CERTIFICADO |
| `RN-FIJ-014` | Reversión por Obra Observada OPEX | El rechazo del acta devuelve la obra al estado `PENDIENTE REVISIÓN` e inscribe el motivo de quiebre seleccionado. | CUALQUIER ESTADO | PENDIENTE REVISIÓN |


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-081`**: Consola de Firma Digital OPEX y Bucle Multinivel (Estado: Draft)
