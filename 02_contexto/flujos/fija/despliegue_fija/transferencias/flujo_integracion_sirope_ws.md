---
id: "FL-FIJ-RT-SIROPEWS"
flow_id: "FLUJO-FIJ-SIROPE"
name: "Flujo de Integración SIROPE Web Service"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
route: "/siropeWS"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Transferencias"
  priority: "Major"
  labels: ["fija", "transferencias", "sirope", "integration"]
legacy_trace:
  route: "/siropeWS"
  controller: "C_sirope"
  method: "enviarTramaSirope"
  permission_db_id: 280
  tables_read: ["planobra", "sirope_trama"]
  views: ["v_sirope_log"]
---

# Especificación Técnico-Funcional Completa: Subflujo de Integración SIROPE (`FLUJO-FIJ-SIROPE`)

> **Flujo Maestro Padre:** [`feature/flujo_solicitud_oc_atencion_global.md`](flujo_solicitud_oc_atencion_global.md)  
> **Flujo de Origen Invocador:** [`feature/flujo_solicitud_oc_capex_creacion.md`](flujo_solicitud_oc_capex_creacion.md)  
> **Identificador de Integración:** `FLUJO-FIJ-SIROPE`  
> **Modelo Principal Backend:** `application/models/mf_servicios/Modelo Integración SIROPE`  
> **Controlador Inbound / WSDL:** `application/controllers/cf_servicios/c_integracion_sirope_envio_materiales.php` (`POST /sendlmcm`)  
> **Controlador de Carga Masiva:** `application/controllers/cf_sirope/c_carga_sirope.php` (`GET /upsirope`)  
> **Tablas Afines:** `log_trama_sirope`, `log_tramas_sirope_filter`, `sirope_ot`, `sirope_orden_trabajo`, `planobra_po_material_x_sirope`  
> **Dominio:** Red Fija (`fija`)  

---

## 1. Alcance, Propósito y Valor Operativo de la Integración SIROPE

El módulo de **Integración SIROPE (Sistema de Redes Ópticas y Planta Externa)** actúa como la plataforma central de sincronización topológica entre el orquestador **HubLean (PlanObra 2.0)** y la infraestructura óptica de **Telefónica del Perú**.

### 1.1 Funciones Principales:
1. **Alta y Creación Desatendida de OT (`operacion = 'PROJECT'`):** Emisión automática de la Orden de Trabajo (OT) de Fibra Óptica (`FO`), Coaxial (`COAX`) o Acometida (`AC`) cuando una Orden de Compra (OC) es aprobada y **ATENDIDA** en la Atención Masiva.
2. **Actualización de Topología Óptica (`operacion = 'UPDATE_DATABASE'`):** Registro e inyección de infraestructura en nodos B2B y proyectos de Crecimiento Vertical (Edificios FTTH).
3. **Envío de Lista de Materiales (`POST /sendlmcm`):** Transmisión síncrona de listas de materiales (LMM) de las Pos para validación y reserva en los almacenes de planta externa.
4. **Validación de Estados de Cierre Técnico (Estados 1 al 4):** Control técnico estricto previo a la liquidación económica y certificación.

---

## 2. Definición Protocolar, Endpoints y Métodos de Envío

| Tipo de Tráfico | Protocolo / Formato | Endpoint Target / Método | Clase Invocadora | Descripción / Uso |
|---|---|---|---|---|
| **Outbound (HubLean $\rightarrow$ SIROPE)** | Web Service SOAP / WSDL (NuSOAP Client) | `config_item('sirope_ws_url')` (`ejecutar servicio web de integración`) | `Modelo Integración SIROPE` | Envío de alta de OT y actualización de topología óptica. |
| **Inbound (SIROPE $\rightarrow$ HubLean)** | WSDL NuSOAP Server / Respuesta de Datos Payload | `POST /sendlmcm` | `c_integracion_sirope_envio_materiales.php` | Recepción de listas de materiales y confirmación de reserva. |
| **Carga Masiva UI** | HTTP POST Multipart Excel | `GET /upsirope` (`v_carga_sirope`) | `c_carga_sirope.php` | Consola de carga manual de tramas y concialación de OTs SIROPE. |

---

## 3. Estrategia de Estructura de Datos (Payloads Request / Response)

### 3.1 Payload de Salida Respuesta de Datos/XML (`ejecutar servicio web de integración` - Alta de OT en SIROPE)

Al atender la Orden de Compra en el método `atencionSolicitudesCapexCreacion()`, HubLean despacha el siguiente payload estructural hacia SIROPE:

```json
{
  "header": {
    "sistemaOrigen": "PlanObra 2.0 (HubLean)",
    "timestamp": "2026-09-24 22:20:00",
    "usuarioOperador": "ORDEN COMPRA ATENDIDA"
  },
  "body": {
    "itemplan": "26-08-073",
    "codigoOT": "26-08-073FO",
    "fechaInicio": "2026-09-24",
    "fechaFin": "2026-10-01",
    "tipoOperacion": "PROJECT",
    "idSubProyecto": 563,
    "idEmpresaColab": 6,
    "jefatura": "LIMA NORTE",
    "idZonal": 8
  }
}
```

### 3.2 Payload de Respuesta de SIROPE (Response 200 OK)

```json
{
  "codRespuesta": "0",
  "msjRespuesta": "Orden de Trabajo (OT) creada exitosamente en el inventario SIROPE",
  "idOtSirope": "SIR-2026-99042",
  "estadoOt": "CREADO",
  "fechaRegistro": "2026-09-24 22:20:01"
}
```

### 3.3 Payload Inbound de Lista de Materiales (`POST /sendlmcm`)

```json
{
  "itemplan": "26-08-073",
  "codigoPo": "PO-2026-10293",
  "valeReserva": "VR-9902341",
  "idEstacion": 5,
  "idJefatura": 12,
  "materiales": [
    {
      "idMaterial": "5000025716",
      "tipoMaterial": "FO",
      "costoMaterial": 45.50,
      "cantidad": 120
    },
    {
      "idMaterial": "5000023732",
      "tipoMaterial": "HERRAJE",
      "costoMaterial": 15.20,
      "cantidad": 30
    }
  ]
}
```

---

## 4. Diagrama de Secuencia de Integración E2E (Humano Entendible)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Humano / Bot RPA
    participant AT as Controlador Orquestador
    participant SIR as Modelo Transaccional
    participant WS as Web Service SIROPE (SOAP / WSDL)
    participant DB as gics_sisego_db (log_trama_sirope / sirope_ot)

    U->>AT: 1. Asigna Orden de Compra (#preLoadFile -> /saPoMoOCMas)
    AT->>AT: 2. Verifica idSubProyecto en (653, 658, 13, 693, 664, 51...)
    AT->>SIR: 3. Invoca Ejecutar Integración Web Service SIROPE
    SIR->>SIR: 4. Construye payload con metadata de Central y Jefatura (getDetailsItemplanSirope)
    SIR->>WS: 5. Despacha Petición HTTP WSDL/SOAP a SIROPE
    WS-->>SIR: 6. Retorna confirmación Objeto Transaccional { codRespuesta: 0, idOtSirope: 'SIR-99042' }
    SIR->>DB: 7. Inyecta log inmutable en log_trama_sirope y actualiza sirope_ot (estado_sirope = 1)
    SIR-->>AT: 8. Retorna EXIT_SUCCESS y prosigue la derivación de estado de obra
```

---

## 5. Máquina de Estados Técnicos SIROPE (Estados 1 al 4)

Para que una obra pase a liquidación física y certificación, la OT SIROPE debe transicionar a través de los siguientes 4 estados:

| Estado SIROPE | Denominación Técnica | Descripción y Criterio de Aceptación | Bloquea Certificación |
|---|---|---|---|
| **Estado 1** | `CREADO / ASIGNADO` | OT emitida por `ejecutar servicio web de integración` registrada en el inventario. | 🔴 SÍ (Pendiente de Obra) |
| **Estado 2** | `EN EJECUCION` | Cuadrilla de la contrata recepciona la OT en app móvil de campo. | 🔴 SÍ (Obra en Proceso) |
| **Estado 3** | `TENSIÓN Y EMPALME` | Tendido de cable óptico y empalmes en CTO concluidos en campo. | 🟡 PARCIAL (`RN-FIJ-013`) |
| **Estado 4** | `POWER OPTIC CONFORME` | Medición de potencia óptica y reflectometría (OTDR) conforme. | 🟢 NO (Habilitado para Certificación) |

---

## 6. Consultas SQL Completa del Subflujo SIROPE

### 6.1 Obtención de Metadata de Itemplan, Central y Jefatura SAP
```sql
SELECT 
    po.itemplan, 
    po.idSubProyecto, 
    po.idEmpresaColab, 
    po.paquetizado_fg, 
    c.jefatura AS jefatura_central,
    COALESCE(jse1.idJefatura, jse2.idJefatura) AS idJefatura 
FROM planobra po 
LEFT JOIN pqt_central c ON po.idCentral = c.idCentral 
LEFT JOIN jefatura_sap jsap1 ON c.jefatura = jsap1.descripcion 
LEFT JOIN jefatura_sap_x_empresacolab jse1 
    ON jse1.idJefatura = jsap1.idJefatura AND jse1.idEmpresaColab = po.idEmpresaColab 
LEFT JOIN jefatura_sap jsap2 ON po.idZonal = jsap2.idZonal 
LEFT JOIN jefatura_sap_x_empresacolab jse2 
    ON jse2.idJefatura = jsap2.idJefatura AND jse2.idEmpresaColab = po.idEmpresaColab 
WHERE po.itemplan = ?;
```

### 6.2 Auditoría Inmutable de Trama Enviada y Recibida (`log_trama_sirope`)
```sql
INSERT INTO log_trama_sirope (
    itemplan,
    codigo_ot,
    trama_enviada,
    trama_recibida,
    estado_respuesta,
    fecha_registro
) VALUES (?, ?, ?, ?, ?, NOW());
```

### 6.3 Actualización de Estado en la Tabla Maestro `sirope_ot`
```sql
INSERT INTO sirope_ot (
    itemplan,
    codigo_ot,
    estado_sirope,
    fecha_registro
) VALUES (?, ?, 1, NOW())
ON DUPLICATE KEY UPDATE 
    estado_sirope = VALUES(estado_sirope),
    fecha_registro = NOW();
```

---

## 7. Manejo de Excepciones y Regla de Bypass SIROPE (`RN-FIJ-029`)

1. **Reintentos Asíncronos Desatendidos:** Si la llamada a SIROPE da timeout o `HTTP 500`, el registro se marca como `'ERROR'` en `log_trama_sirope`. El cron nocturno procesa la cola de reintentos sin interrumpir la atención de la OC en HubLean.
2. **Bypass de Excepción SIROPE (`RN-FIJ-029`):** Subproyectos especiales configurados con `flg_bypass_sirope = 1` eximen la validación de Estados 3 y 4 en SIROPE, permitiendo liquidar la obra y emitir la acta de certificación de forma inmediata.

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

## 8. Enrutamiento y Frecuencia Relativa de Invocaciones (%)

| Endpoint Ruta | Método | Frecuencia Relativa (%) | Jerarquía Padre DB | ID Permiso BD | Módulo GESOSIS | Estado |
| :--- | :---: | :---: | :--- | :---: | :--- | :---: |
| `sendlmcm` | `POST` | 55.2 % | `N/A (Acceso Directo)` | - | Inbound Materiales SIROPE | `ACTIVO` |
| `resendsiropemn` | `POST` | 39.4 % | `N/A (Acceso Directo)` | - | Tramas SIROPE/SIOM/RPA | `ACTIVO` |
| `upsirope` | `GET` | 3.3 % | `Transferencias` | `133` | Transferencia Sirope | `ACTIVO` |
| `sendlmcm` | `GET` | 2.5 % | `N/A (Acceso Directo)` | - | Inbound Materiales SIROPE | `ACTIVO` |
