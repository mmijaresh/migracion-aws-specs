---
id: "HU-FIJ-220"
title: "Especificación Técnica: Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-219"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-058"
  - "RN-FIJ-VR-CALC"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-220 — Especificación Técnica: Gestión de Grilla de Materiales de Obra, Incorporación de Kit Material y Cálculo Reactivo Multi-Operación

> **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`)  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la gestión de la grilla de materiales, incorporación de kit y dimensionamiento reactivo en la consola de Solicitud de Vale de Reserva se implementa bajo un esquema desacoplado, optimizado para alto rendimiento en UI y consistencia transaccional en backend:

```
[ Frontend: Angular 18+ (Signals / Computed / Reactive State) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                     OAuth2 / JWT Token Validation (ABAC)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: MaterialesGestionVrController
              ├── Security: EeccMultiTenantFilter (RN-GLO-002)
              ├── Service: MaterialesGestionVrService
              │     ├── 1. Consultar Partidas Aprobadas PO (RN-FIJ-001)
              │     ├── 2. Listar Catálogo Kit Material Homologado (RN-FIJ-058)
              │     └── 3. Validar Movimientos y Fórmulas (RN-FIJ-VR-CALC)
              └── Repository: PoMaterialRepository & CatalogoKitRepository
                                    │
                         Spring Data JPA / HikariCP
                                    ▼
       [ Amazon Aurora PostgreSQL 16 (Serverless v2 Reader/Writer) ]
          ├── po_material (Partidas y Metrados Base de la PO)
          ├── catalogo_kit_material (Catálogo Homologado por Tipología)
          └── solicitud_vale_reserva_detalle (Detalle de Movimientos VR)
```

### Componentes Arquitecturales
- **Backend Runtime:** Java 21 LTS con Spring Boot 3.3.x, empleando Virtual Threads (Project Loom) para consultas concurrentes de catálogos y persistencia optimizada.
- **Frontend SPA:** Angular 18+ con arquitectura reactiva basada en Signals (`computed`, `signal`), ejecutando el recálculo determinístico de saldos sobrantes e indicadores económicos en memoria del cliente sin latencia de red.
- **Base de Datos:** Amazon Aurora PostgreSQL 16 Serverless v2 con particionamiento lógico por año y llaves compuestas optimizadas para lectura de partidas de obra.
- **Seguridad Perimetral:** AWS WAF v2 y Amazon API Gateway validando claims JWT (`custom:eecc_id == itemplan.eecc_id`) para aislamiento estricto de contratas colaboradoras.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

### 2.1 Matriz de Control de Acceso (RBAC / ABAC)
El acceso a la lectura de materiales y dimensionamiento de VR está gobernado por el Permiso de Base de Datos ID `125` (`getSolicitudVR`, dependiente de ID `229` Gestión VR).

| Perfil / Rol | Scope JWT Requerido | Permiso BD (ID) | Nivel de Acceso | Validación de Tenencia (ABAC) |
| :--- | :--- | :---: | :--- | :--- |
| `TERRITORIO_INGENIERIA_CONTRATAS` | `fija:materiales:read`, `fija:vr:request:create` | `125` | Operador Principal (EECC) | Acceso restringido: `custom:eecc_id == po.id_empresa_colab`. Puede configurar movimientos e insertar kits. |
| `TERRITORIO_INGENIERIA_GESTOR` | `fija:materiales:read`, `fija:vr:request:create` | `125` | Supervisión TDP | Acceso nacional irrestricto de consulta y validación de partidas. |
| `DESPLIEGUE_SOPORTE` | `fija:materiales:read` | `125` | Soporte Operativo | Consulta y diagnóstico sobre catálogos homologados y kits. |

### 2.2 Inmutabilidad de Catálogo y Precios (`RN-GLO-001`)
- Los campos `codigo_material`, `descripcion_material` y `costo_material` son devueltos por el backend con carácter de solo lectura.
- En el endpoint de validación/envío, el backend vuelve a consultar los precios oficiales en base de datos e ignora cualquier costo enviado en el payload, previniendo alteraciones maliciosas desde el cliente.

---

## 3. Especificación de Endpoints REST (Contratos OpenAPI 3.0)

### 3.1 Obtener Materiales Aprobados de la Orden (PTR)
- **Método y Ruta:** `GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales`
- **Descripción:** Recupera la lista de materiales aprobados asociados a la orden seleccionada en `HU-FIJ-219`.
- **Cabeceras Requeridas:**
  - `Authorization: Bearer <JWT_TOKEN>`
  - `X-Correlation-Id: <UUID>`

#### Parámetros de Ruta
| Parámetro | Tipo | Requerido | Descripción |
| :--- | :--- | :---: | :--- |
| `codigo_po` | `string` | Sí | Código de la orden de trabajo (PTR) aprobada (ej. `2024-0014521`). |

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T18:00:00Z",
  "status": 200,
  "data": {
    "codigo_po": "2024-0014521",
    "itemplan": "24-0012345678",
    "vale_reserva": "4501234",
    "total_partidas": 3,
    "materiales": [
      {
        "id_po_material": 101,
        "nro": 1,
        "codigo_material": "10402520019",
        "descripcion_material": "CABLE FIBRA OPTICA 48 FO AUTO SOPORTADO",
        "costo_material": 235.52,
        "cantidad_obra": 2.00,
        "cantidad_sobrante": 2.00,
        "tipo_movimiento": "SELECCIONAR",
        "cantidad_operar": 0.00,
        "es_kit": false
      },
      {
        "id_po_material": 102,
        "nro": 2,
        "codigo_material": "10402520020",
        "descripcion_material": "FERRETERIA RETENCION TIPO CRUCETA",
        "costo_material": 4.52,
        "cantidad_obra": 150.00,
        "cantidad_sobrante": 150.00,
        "tipo_movimiento": "SELECCIONAR",
        "cantidad_operar": 0.00,
        "es_kit": false
      }
    ]
  }
}
```

---

### 3.2 Consultar Catálogo Homologado para Modal "KIT MATERIAL"
- **Método y Ruta:** `GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}`
- **Descripción:** Retorna los códigos SAP homologados y autorizados para la tipología de obra y estación asociadas a la PTR (`RN-FIJ-058`).

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T18:00:00Z",
  "status": 200,
  "data": {
    "codigo_po": "2024-0014521",
    "subproyecto_codigo": "SP-FO-URBANA",
    "kit_materiales": [
      {
        "nro": 1,
        "codigo_material": "10402520021",
        "descripcion_material": "CAJA EMPALME 128/96 FIBRAS OPTICAS",
        "costo_material": 2.56,
        "homologado": true
      },
      {
        "nro": 2,
        "codigo_material": "10402520022",
        "descripcion_material": "DOMO DE CIERRE RECTO TERMOCONTRAIBLE",
        "costo_material": 18.75,
        "homologado": true
      }
    ]
  }
}
```

---

### 3.3 Pre-validación de Movimientos y Cálculos de Grilla
- **Método y Ruta:** `POST /api/v1/fija/gestion-vr/solicitudes/validar-materiales`
- **Descripción:** Valida la coherencia de los movimientos configurados antes de autorizar la transición hacia la evaluación de exceso presupuestal (`HU-FIJ-221`).

#### Payload de Solicitud (`POST`)
```json
{
  "codigo_po": "2024-0014521",
  "itemplan": "24-0012345678",
  "movimientos": [
    {
      "codigo_material": "10402520019",
      "costo_material": 235.52,
      "cantidad_obra": 2.00,
      "tipo_movimiento": "ADICIONAR",
      "cantidad_operar": 3.00
    },
    {
      "codigo_material": "10402520020",
      "costo_material": 4.52,
      "cantidad_obra": 150.00,
      "tipo_movimiento": "DEVOLUCION",
      "cantidad_operar": 50.00
    },
    {
      "codigo_material": "10402520021",
      "costo_material": 2.56,
      "cantidad_obra": 0.00,
      "tipo_movimiento": "MODIFICAR",
      "cantidad_operar": 5.00
    }
  ]
}
```

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T18:00:00Z",
  "status": 200,
  "data": {
    "es_valido": true,
    "total_variacion_adicional": 719.36,
    "total_items_modificados": 3,
    "movimientos_validados": [
      {
        "codigo_material": "10402520019",
        "cantidad_sobrante_calculada": 5.00,
        "impacto_economico": 706.56
      },
      {
        "codigo_material": "10402520020",
        "cantidad_sobrante_calculada": 100.00,
        "impacto_economico": -226.00
      },
      {
        "codigo_material": "10402520021",
        "cantidad_sobrante_calculada": 5.00,
        "impacto_economico": 12.80
      }
    ]
  }
}
```

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- Tipo ENUM para operaciones en grilla de materiales
CREATE TYPE fija_gestion_vr.tipo_movimiento_material_enum AS ENUM (
    'SELECCIONAR',
    'ADICIONAR',
    'DEVOLUCION',
    'MODIFICAR'
);

-- 1. Tabla de Materiales Base de la Orden (PTR)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.po_material (
    id_po_material          BIGSERIAL PRIMARY KEY,
    codigo_po               VARCHAR(30) NOT NULL,
    itemplan                VARCHAR(30) NOT NULL,
    codigo_material         VARCHAR(20) NOT NULL,
    descripcion_material    VARCHAR(250) NOT NULL,
    costo_material          NUMERIC(14, 2) NOT NULL CHECK (costo_material >= 0),
    cantidad_obra           NUMERIC(14, 2) NOT NULL CHECK (cantidad_obra >= 0),
    activo                  BOOLEAN NOT NULL DEFAULT TRUE,
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_po_material UNIQUE (codigo_po, codigo_material)
);

CREATE INDEX idx_po_material_po ON fija_gestion_vr.po_material(codigo_po);
CREATE INDEX idx_po_material_codigo ON fija_gestion_vr.po_material(codigo_material);

-- 2. Catálogo Oficial de Kit de Materiales Homologados (RN-FIJ-058)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.catalogo_kit_material (
    id_kit_material         BIGSERIAL PRIMARY KEY,
    codigo_subproyecto      VARCHAR(30) NOT NULL,
    codigo_material         VARCHAR(20) NOT NULL,
    descripcion_material    VARCHAR(250) NOT NULL,
    costo_material          NUMERIC(14, 2) NOT NULL CHECK (costo_material >= 0),
    homologado              BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_vigencia_desde    DATE NOT NULL,
    fecha_vigencia_hasta    DATE,
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_catalogo_kit UNIQUE (codigo_subproyecto, codigo_material)
);

CREATE INDEX idx_catalogo_kit_subproyecto ON fija_gestion_vr.catalogo_kit_material(codigo_subproyecto);

-- 3. Detalle de Movimientos de la Solicitud VR
CREATE TABLE IF NOT EXISTS fija_gestion_vr.solicitud_vale_reserva_detalle (
    id_solicitud_detalle    BIGSERIAL PRIMARY KEY,
    id_solicitud_vr         BIGINT, -- Se asocia formalmente en HU-FIJ-221
    codigo_po               VARCHAR(30) NOT NULL,
    codigo_material         VARCHAR(20) NOT NULL,
    descripcion_material    VARCHAR(250) NOT NULL,
    costo_material          NUMERIC(14, 2) NOT NULL,
    cantidad_obra           NUMERIC(14, 2) NOT NULL,
    tipo_movimiento         fija_gestion_vr.tipo_movimiento_material_enum NOT NULL DEFAULT 'SELECCIONAR',
    cantidad_operar         NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    cantidad_sobrante       NUMERIC(14, 2) NOT NULL,
    es_kit                  BOOLEAN NOT NULL DEFAULT FALSE,
    created_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    CONSTRAINT chk_sobrante_no_negativo CHECK (cantidad_sobrante >= 0)
);

CREATE INDEX idx_solicitud_detalle_po ON fija_gestion_vr.solicitud_vale_reserva_detalle(codigo_po);
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Operador EECC (Navegador)
    participant Angular as SPA Angular 18+ (Signals)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Amazon Aurora PostgreSQL

    Note over Contrata, Aurora: 1. Carga Inicial de Materiales Aprobados (HU-FIJ-219 completado)
    Contrata->>Angular: Selecciona PTR aprobada
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/ptrs/{codigo_po}/materiales
    APIGW->>Backend: Validar JWT + Delegar llamada
    Backend->>Aurora: SELECT * FROM po_material WHERE codigo_po = ?
    Aurora-->>Backend: Registros de partidas base
    Backend-->>Angular: 200 OK con lista de materiales (8 columnas)
    Angular-->>Contrata: Renderiza tblMaterialesObra (Cabecera #004f71)

    Note over Contrata, Aurora: 2. Incorporación de Nuevo Material desde Modal KIT
    Contrata->>Angular: Clic en botón "nuevo material"
    Angular->>APIGW: GET /api/v1/fija/gestion-vr/kit-materiales/{codigo_po}
    APIGW->>Backend: Consultar kit homologado
    Backend->>Aurora: SELECT * FROM catalogo_kit_material WHERE subproyecto = ?
    Aurora-->>Backend: Lista de códigos homologados
    Backend-->>Angular: 200 OK (KitMaterialResponse)
    Angular-->>Contrata: Despliega modal "KIT MATERIAL" (tblCatalogoKit)
    Contrata->>Angular: Marca checkbox 'chkSeleccionarKit' y confirma
    Angular-->>Contrata: Emite MSG-FIJ-646 ("Se ingreso material...")
    Angular->>Angular: Inyecta fila en grilla con CANTIDAD PARA OBRA = 0.00
    Angular-->>Contrata: Actualiza tblMaterialesObra y cierra modal

    Note over Contrata, Aurora: 3. Configuración Multi-Operación y Cálculo Reactivo Local
    Contrata->>Angular: Selecciona TIPO (Adicionar / Devolucion / Modificar) y digita CANTIDAD
    alt Devolución con cantidad > asignada en obra
        Angular->>Angular: Validar RN-FIJ-VR-CALC (CANTIDAD > OBRA)
        Angular-->>Contrata: 🔴 Borde rojo + MSG-FIJ-643 (Saldo negativo no permitido)
        Angular->>Angular: Bloquea botón "Aceptar"
    else Operación Válida
        Angular->>Angular: Recalcular CANTIDAD SOBRANTE (Fórmulas determinísticas)
        Angular->>Angular: Recalcular indicador dinámico "total: [importe]"
        Angular-->>Contrata: Refleja nuevos saldos y total: 719.36 en magenta
    end

    Note over Contrata, Aurora: 4. Aceptación y Pre-validación Downstream
    Contrata->>Angular: Clic en botón "Aceptar"
    Angular->>APIGW: POST /api/v1/fija/gestion-vr/solicitudes/validar-materiales
    APIGW->>Backend: Verificar reglas de negocio en servidor
    Backend->>Backend: Validar que no existan saldos negativos ni inconsistencias
    Backend-->>Angular: 200 OK (Validación Exitosa)
    Angular-->>Contrata: Habilita transición a HU-FIJ-221 (Evaluación Presupuestal)
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.util.List;

public final class MaterialesDtos {

    public record MaterialObraResponse(
        @JsonProperty("id_po_material") Long idPoMaterial,
        @JsonProperty("nro") Integer nro,
        @JsonProperty("codigo_material") String codigoMaterial,
        @JsonProperty("descripcion_material") String descripcionMaterial,
        @JsonProperty("costo_material") BigDecimal costoMaterial,
        @JsonProperty("cantidad_obra") BigDecimal cantidadObra,
        @JsonProperty("cantidad_sobrante") BigDecimal cantidadSobrante,
        @JsonProperty("tipo_movimiento") String tipoMovimiento,
        @JsonProperty("cantidad_operar") BigDecimal cantidadOperar,
        @JsonProperty("es_kit") boolean esKit
    ) {}

    public record KitMaterialResponse(
        @JsonProperty("nro") Integer nro,
        @JsonProperty("codigo_material") String codigoMaterial,
        @JsonProperty("descripcion_material") String descripcionMaterial,
        @JsonProperty("costo_material") BigDecimal costoMaterial,
        @JsonProperty("homologado") boolean homologado
    ) {}

    public record MovimientoItemRequest(
        @NotBlank @JsonProperty("codigo_material") String codigoMaterial,
        @NotNull @JsonProperty("costo_material") BigDecimal costoMaterial,
        @NotNull @JsonProperty("cantidad_obra") BigDecimal cantidadObra,
        @NotBlank @JsonProperty("tipo_movimiento") String tipoMovimiento,
        @NotNull @DecimalMin("0.00") @JsonProperty("cantidad_operar") BigDecimal cantidadOperar
    ) {}

    public record ValidarMaterialesRequest(
        @NotBlank @JsonProperty("codigo_po") String codigoPo,
        @NotBlank @JsonProperty("itemplan") String itemplan,
        @NotNull @JsonProperty("movimientos") List<MovimientoItemRequest> movimientos
    ) {}

    public record MovimientoValidadoResponse(
        @JsonProperty("codigo_material") String codigoMaterial,
        @JsonProperty("cantidad_sobrante_calculada") BigDecimal cantidadSobranteCalculada,
        @JsonProperty("impacto_economico") BigDecimal impactoEconomico
    ) {}

    public record ValidarMaterialesResponse(
        @JsonProperty("es_valido") boolean esValido,
        @JsonProperty("total_variacion_adicional") BigDecimal totalVariacionAdicional,
        @JsonProperty("total_items_modificados") int totalItemsModificados,
        @JsonProperty("movimientos_validados") List<MovimientoValidadoResponse> movimientosValidados
    ) {}
}
```

---

### 6.2 Interfaces y Modelos TypeScript (Angular 18+)

```typescript
export type TipoMovimiento = 'SELECCIONAR' | 'ADICIONAR' | 'DEVOLUCION' | 'MODIFICAR';

export interface MaterialObra {
  idPoMaterial?: number;
  nro: number;
  codigoMaterial: string;
  descripcionMaterial: string;
  costoMaterial: number;
  cantidadObra: number;
  cantidadSobrante: number;
  tipoMovimiento: TipoMovimiento;
  cantidadOperar: number;
  esKit: boolean;
  tieneError?: boolean;
  mensajeError?: string;
}

export interface KitMaterial {
  nro: number;
  codigoMaterial: string;
  descripcionMaterial: string;
  costoMaterial: number;
  homologado: boolean;
  seleccionado?: boolean;
}

export interface ResumenVariacionGrilla {
  totalImporteVariacion: number;
  itemsModificados: number;
  esFormularioValido: boolean;
}
```

---

## 7. Algoritmo de Cálculo Reactivo y Validaciones de Negocio (`RN-FIJ-VR-CALC`)

### 7.1 Lógica Determinística por Fila
El cálculo reactivo de la columna `CANTIDAD SOBRANTE` ($S_i$) en base al metrado de obra ($O_i$), el tipo de movimiento y la cantidad operada ($C_i$) se define formalmente como:

$$S_i = \begin{cases} 
O_i & \text{si } \text{tipo} = \text{SELECCIONAR} \\
O_i + C_i & \text{si } \text{tipo} = \text{ADICIONAR } (C_i > 0) \\
O_i - C_i & \text{si } \text{tipo} = \text{DEVOLUCION } (0 < C_i \le O_i) \\
C_i & \text{si } \text{tipo} = \text{MODIFICAR } (C_i \ge 0)
\end{cases}$$

### 7.2 Lógica del Indicador Económico Acumulado (`total: [importe]`)
La etiqueta dinámica superior acumula el valor monetario de las variaciones positivas adicionadas:

$$T_{\text{adicional}} = \sum_{i \in \text{Items Adicionados}} (C_i \times P_i) + \sum_{j \in \text{Kits Modificados}} (C_j \times P_j)$$

donde $P$ corresponde al `costo_material` oficial de cada código SAP.

---

## 8. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Regla / Mensaje Asociado | Causa y Resolución |
| :--- | :---: | :--- | :--- |
| `ERR_SALDO_NEGATIVO` | `422 Unprocessable Entity` | `MSG-FIJ-643` | La cantidad a devolver excede el metrado asignado. Corregir el valor a $C_i \le O_i$. |
| `ERR_CANTIDAD_INVALIDA` | `400 Bad Request` | `MSG-FIJ-644` | Operación Adicionar configurada con cantidad $\le 0$. Se requiere un número positivo. |
| `ERR_SIN_MOVIMIENTOS` | `400 Bad Request` | `MSG-FIJ-645` | Clic en "Aceptar" sin configurar ningún movimiento. Modificar al menos una fila. |
| `ERR_MATERIAL_NO_HOMOLOGADO` | `403 Forbidden` | `RN-FIJ-058` | Intento de incorporar un código SAP no autorizado para la tipología de la obra. |

---

## 9. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 9.1 Métricas Micrometer
- `fija.vr.materiales.consultas`: Contador de peticiones al listado de materiales de la orden por contrata.
- `fija.vr.kit.incorporaciones`: Contador de materiales inyectados a la grilla desde el modal `KIT MATERIAL`.
- `fija.vr.calculo.errores_devolucion`: Contador de intentos de devolución con saldo negativo (`MSG-FIJ-643`).

### 9.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T18:00:00.125Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "8a7c2b5e1d904f3a",
  "span_id": "c3e1f0a2d5b67891",
  "event": "MATERIAL_KIT_INCORPORADO",
  "codigo_po": "2024-0014521",
  "itemplan": "24-0012345678",
  "codigo_material": "10402520021",
  "costo_unitario": 2.56,
  "usuario_id": "US_EECC_1204",
  "eecc_id": "CONTRATA_LIMA_SUR",
  "mensaje": "Material de kit homologado incorporado exitosamente a la grilla de dimensionamiento"
}
```

---

## 10. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, OnInit, computed, signal } from '@angular/core';
import { MaterialObra, KitMaterial, ResumenVariacionGrilla } from './materiales-gestion-vr.models';
import { MaterialesGestionVrService } from './materiales-gestion-vr.service';

@Component({
  selector: 'app-materiales-gestion-vr',
  standalone: true,
  templateUrl: './materiales-gestion-vr.component.html',
  styleUrls: ['./materiales-gestion-vr.component.scss']
})
export class MaterialesGestionVrComponent implements OnInit {

  readonly codigoPo = signal<string>('2024-0014521');
  readonly materiales = signal<MaterialObra[]>([]);
  readonly catalogoKit = signal<KitMaterial[]>([]);
  readonly modalKitAbierto = signal<boolean>(false);
  readonly mensajeConfirmacion = signal<string | null>(null);

  // Señal computada para el cálculo reactivo del total económico acumulado (RN-FIJ-VR-CALC)
  readonly totalVariacion = computed<number>(() => {
    return this.materiales().reduce((acum, item) => {
      if (item.tipoMovimiento === 'ADICIONAR' && item.cantidadOperar > 0) {
        return acum + (item.cantidadOperar * item.costoMaterial);
      }
      if (item.tipoMovimiento === 'MODIFICAR' && item.esKit && item.cantidadOperar > 0) {
        return acum + (item.cantidadOperar * item.costoMaterial);
      }
      return acum;
    }, 0);
  });

  // Señal computada para verificar si existen errores de validación en la grilla
  readonly formularioValido = computed<boolean>(() => {
    const items = this.materiales();
    const tieneMovimientos = items.some(m => m.tipoMovimiento !== 'SELECCIONAR');
    const tieneErrores = items.some(m => m.tieneError === true);
    return tieneMovimientos && !tieneErrores;
  });

  constructor(private readonly materialesService: MaterialesGestionVrService) {}

  ngOnInit(): void {
    this.cargarMaterialesObra(this.codigoPo());
  }

  cargarMaterialesObra(codigoPo: string): void {
    this.materialesService.obtenerMaterialesPo(codigoPo).subscribe({
      next: (data) => this.materiales.set(data),
      error: (err) => console.error('Error al cargar materiales base:', err)
    });
  }

  abrirModalKit(): void {
    this.materialesService.obtenerKitMateriales(this.codigoPo()).subscribe({
      next: (data) => {
        this.catalogoKit.set(data);
        this.modalKitAbierto.set(true);
      }
    });
  }

  cerrarModalKit(): void {
    this.modalKitAbierto.set(false);
  }

  confirmarIncorporacionKit(): void {
    const seleccionados = this.catalogoKit().filter(k => k.seleccionado);
    if (seleccionados.length === 0) {
      this.cerrarModalKit();
      return;
    }

    const nuevosMateriales: MaterialObra[] = seleccionados.map((item, idx) => ({
      nro: this.materiales().length + idx + 1,
      codigoMaterial: item.codigoMaterial,
      descripcionMaterial: item.descripcionMaterial,
      costoMaterial: item.costoMaterial,
      cantidadObra: 0.00,
      cantidadSobrante: 0.00,
      tipoMovimiento: 'SELECCIONAR',
      cantidadOperar: 0.00,
      esKit: true
    }));

    this.materiales.update(lista => [...lista, ...nuevosMateriales]);
    this.mensajeConfirmacion.set('Se ingreso material para la solicitud'); // MSG-FIJ-646
    this.cerrarModalKit();
  }

  onTipoChange(index: number, nuevoTipo: string): void {
    this.materiales.update(lista => {
      const items = [...lista];
      const target = { ...items[index], tipoMovimiento: nuevoTipo as any };
      this.recalcularFila(target);
      items[index] = target;
      return items;
    });
  }

  onCantidadChange(index: number, nuevaCantidad: number): void {
    this.materiales.update(lista => {
      const items = [...lista];
      const target = { ...items[index], cantidadOperar: nuevaCantidad };
      this.recalcularFila(target);
      items[index] = target;
      return items;
    });
  }

  private recalcularFila(item: MaterialObra): void {
    item.tieneError = false;
    item.mensajeError = undefined;

    switch (item.tipoMovimiento) {
      case 'SELECCIONAR':
        item.cantidadSobrante = item.cantidadObra;
        item.cantidadOperar = 0;
        break;
      case 'ADICIONAR':
        if (item.cantidadOperar <= 0) {
          item.tieneError = true;
          item.mensajeError = 'Debe ingresar una cantidad mayor a cero para operaciones de tipo Adicionar.'; // MSG-FIJ-644
        }
        item.cantidadSobrante = Number((item.cantidadObra + (item.cantidadOperar || 0)).toFixed(2));
        break;
      case 'DEVOLUCION':
        if (item.cantidadOperar > item.cantidadObra) {
          item.tieneError = true;
          item.mensajeError = 'La cantidad a devolver no puede exceder la cantidad asignada para obra (saldo negativo no permitido).'; // MSG-FIJ-643
          item.cantidadSobrante = 0;
        } else {
          item.cantidadSobrante = Number((item.cantidadObra - (item.cantidadOperar || 0)).toFixed(2));
        }
        break;
      case 'MODIFICAR':
        item.cantidadSobrante = Number((item.cantidadOperar || 0).toFixed(2));
        break;
    }
  }
}
```

---

## 11. Estrategia de Pruebas Automatizadas (TDD)

### 11.1 Pruebas Unitarias de Backend (JUnit 5 + Mockito)
- **`debeRecalcularSobranteCorrectamenteSegunReglaRNFIJVRCalc`:** Verifica que para `ADICIONAR`, `DEVOLUCION` y `MODIFICAR` las fórmulas matemáticas coincidan con la especificación.
- **`debeLanzarExcepcionCuandoDevolucionExcedeCantidadObra`:** Comprueba que un intento de devolución de $151$ sobre $150$ lance `ReglaNegocioException` con código `MSG-FIJ-643`.
- **`debeIncorporarPartidasDeKitConCantidadObraEnCero`:** Constata que las partidas nuevas añadidas desde `catalogo_kit_material` se instancien con `cantidad_obra = 0.00` y emitan `MSG-FIJ-646`.

### 11.2 Pruebas de Frontend (Jasmine / Karma)
- **`should calculate total accumulation reactively when adding items`:** Comprueba que al agregar $3$ unidades a $235.52$ y $5$ unidades a $2.56$, el computed `totalVariacion()` devuelva exactamente `719.36`.
- **`should flag error and disable submit when devolucion exceeds obra`:** Valida que el computed `formularioValido()` sea `false` cuando una fila contenga `tieneError = true`.
