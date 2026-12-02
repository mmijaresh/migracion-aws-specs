---
id: "HU-FIJ-215"
title: "Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-028"
  - "RN-FIJ-035"
  - "RN-FIJ-073"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-215 — Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR

> **Módulo:** HubLean → Gestión VR → Bandeja Atención Solicitud VR (`/getBandejaAtencionSolicitud`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3 (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica de la bandeja de atención de solicitudes VR está concebida bajo un modelo estrictamente desacoplado, optimizado para operaciones de solo lectura de alta eficiencia:

| Capa Arquitectural | Tecnología Seleccionada | Justificación y Rol en la Solución |
| :--- | :--- | :--- |
| **Frontend Framework** | Angular 18+ (Standalone Components) | Arquitectura reactiva con Signals, Reactive Forms para el panel de 6 filtros y tabla interactiva con cliente de paginación y ordenamiento. |
| **Backend Microservicio** | Spring Boot 3.3+ (Java 21 LTS) | Microservicio `fija-gestion-vr-service`. Capa de consulta `@Transactional(readOnly = true)` con especificaciones JPA dinámicas (`JpaSpecificationExecutor`). |
| **Seguridad y Tenencia** | AWS API Gateway + OAuth2 / JWT | Control perimetral de scopes (`fija:vr:status:read`), resolución de claims ABAC y aislamiento multi-tenant para Empresas Colaboradoras. |
| **Base de Datos Relacional** | Amazon Aurora PostgreSQL Serverless v2 | Motor relacional transaccional. Índices B-Tree compuestos sobre `solicitud_vale_reserva` para acelerar consultas multi-filtro y evitar full table scans (`RN-FIJ-073`). |
| **Observabilidad** | OpenTelemetry + CloudWatch Logs | Traza distribuida correlacionando latencia de filtros y métricas de contención de queries masivas sin filtros. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

### 2.1 Modelo de Autorización y Scopes Requeridos
El acceso a la bandeja se rige bajo el principio de menor privilegio:

```text
Scope Mandatorio: fija:vr:status:read
Scope Complementario: fija:materiales:read
Permiso Legado Equivalente: ID_PERMISO_BANDEJA_ATENCION_SOLICITUD (ID 129)
Claims Evaluados:
  - exp > now()
  - iss == "https://cognito-idp.us-east-1.amazonaws.com/{userPoolId}"
  - custom:segmento == "FIJA"
  - authorities CONTAINS "SCOPE_fija:vr:status:read"
```

### 2.2 Política de Aislamiento Multi-tenant (EECC vs. Integratel TDP)
* **Empresas Colaboradoras (EECC):** Si el token JWT contiene el claim de contrata (`custom:empresa_colab != null`), el backend inyecta forzosamente la condición `AND svr.id_empresa_colab = :claimEmpresaColab` en la consulta JPA. En el cliente, el selector `cboEecc` se bloquea en modo solo lectura (`disabled: true`).
* **Integratel (TDP):** Sin restricción de tenencia zonal/contrata. Pueden consultar cualquier empresa colaboradora o el consolidado nacional.

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

### 3.1 Endpoint de Consulta Paginada de Solicitudes VR

```http
POST /api/v1/fija/gestion-vr/atencion-solicitudes/consultar
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json
Accept: application/json
```

#### Request Body Schema (`FiltroAtencionSolicitudRequest`)
```json
{
  "idJefatura": "LIMA",
  "idEmpresaColab": 2,
  "fase": 2026,
  "tipoSolicitud": "Adicionar",
  "estadoAtencion": "Atencion Parcial",
  "itemplan": "26-9425212545",
  "page": 0,
  "size": 15,
  "sortBy": "fechaAtencion",
  "sortDir": "DESC"
}
```

#### Regla de Negocio `RN-FIJ-073` en Backend
Si todos los campos de filtro (`idJefatura`, `idEmpresaColab`, `fase`, `tipoSolicitud`, `estadoAtencion`, `itemplan`) son nulos o vacíos, el backend retorna inmediatamente un objeto de paginación vacío sin ejecutar la consulta a base de datos:

```json
{
  "content": [],
  "totalElements": 0,
  "totalPages": 0,
  "pageNumber": 0,
  "pageSize": 15,
  "mensaje": "No se aplicaron filtros de búsqueda. Aplique al menos un criterio para consultar."
}
```

#### Response Body Schema (200 OK - `PageResponse<SolicitudAtencionItemDto>`)
```json
{
  "content": [
    {
      "codigoSolicitud": "201935988",
      "itemplan": "26-9425212545",
      "codigoVr": "6023036",
      "codigoVrRobot": "6023036-R",
      "jefatura": "LIMA",
      "empresaColab": "DOMINION",
      "fase": 2026,
      "tipoSolicitud": "ADICIONAR,MODIFICAR",
      "fechaAtencion": "2026-11-15T14:32:10Z",
      "usuarioValidacion": "JPEREZ",
      "estadoAtencion": "ATENCIÓN TOTAL"
    }
  ],
  "totalElements": 1,
  "totalPages": 1,
  "pageNumber": 0,
  "pageSize": 15
}
```

#### Códigos de Respuesta HTTP
* `200 OK`: Consulta ejecutada exitosamente (con registros o lista vacía si no hubo filtros coincidentes).
* `401 Unauthorized`: Token ausente, firma inválida o sesión expirada (`MSG-FIJ-621`).
* `403 Forbidden`: Usuario sin scope `fija:vr:status:read` (`MSG-FIJ-622`).
* `500 Internal Server Error`: Falla transaccional o indisponibilidad de base de datos.

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Spring Boot 3)

```java
package com.telefonica.fija.gestionvr.dto;

import java.time.Instant;
import java.util.List;

public record FiltroAtencionSolicitudRequest(
    String idJefatura,
    Integer idEmpresaColab,
    Integer fase,
    String tipoSolicitud,
    String estadoAtencion,
    String itemplan,
    Integer page,
    Integer size,
    String sortBy,
    String sortDir
) {
    public boolean tieneAlMenosUnFiltro() {
        return (idJefatura != null && !idJefatura.isBlank()) ||
               idEmpresaColab != null ||
               fase != null ||
               (tipoSolicitud != null && !tipoSolicitud.isBlank()) ||
               (estadoAtencion != null && !estadoAtencion.isBlank()) ||
               (itemplan != null && !itemplan.isBlank());
    }
}

public record SolicitudAtencionItemDto(
    String codigoSolicitud,
    String itemplan,
    String codigoVr,
    String codigoVrRobot,
    String jefatura,
    String empresaColab,
    Integer fase,
    String tipoSolicitud,
    Instant fechaAtencion,
    String usuarioValidacion,
    String estadoAtencion
) {}

public record PageResponse<T>(
    List<T> content,
    long totalElements,
    int totalPages,
    int pageNumber,
    int pageSize
) {
    public static <T> PageResponse<T> vacio(int size) {
        return new PageResponse<>(List.of(), 0L, 0, 0, size);
    }
}
```

### 4.2 Interfaces TypeScript (Frontend Angular 18+)

```typescript
export interface FiltroAtencionSolicitudRequest {
  idJefatura?: string;
  idEmpresaColab?: number;
  fase?: number;
  tipoSolicitud?: string;
  estadoAtencion?: string;
  itemplan?: string;
  page: number;
  size: number;
  sortBy?: string;
  sortDir?: 'ASC' | 'DESC';
}

export interface SolicitudAtencionItem {
  codigoSolicitud: string;
  itemplan: string;
  codigoVr: string;
  codigoVrRobot: string;
  jefatura: string;
  empresaColab: string;
  fase: number;
  tipoSolicitud: string;
  fechaAtencion: string;
  usuarioValidacion: string;
  estadoAtencion: string;
}

export interface PageResponse<T> {
  content: T[];
  totalElements: number;
  totalPages: number;
  pageNumber: number;
  pageSize: number;
}
```

---

## 5. Esquema de Base de Datos y Persistencia (DDL PostgreSQL Aurora)

Para satisfacer la regla `RN-FIJ-073` y optimizar la alta volumetría de `solicitud_vale_reserva`:

```sql
-- Índices para búsqueda multi-filtro sobre solicitud_vale_reserva
CREATE INDEX IF NOT EXISTS idx_solicitud_vr_itemplan 
ON solicitud_vale_reserva (itemplan);

CREATE INDEX IF NOT EXISTS idx_solicitud_vr_eecc_fase 
ON solicitud_vale_reserva (id_empresa_colab, fase);

CREATE INDEX IF NOT EXISTS idx_solicitud_vr_estado 
ON solicitud_vale_reserva (estado_atencion);

-- Consulta de agregación para tipos concatenados (RN-FIJ-035)
-- STRING_AGG(DISTINCT svrd.tipo_solicitud, ',' ORDER BY svrd.tipo_solicitud) AS tipo_solicitud
```

---

## 6. Lógica de Negocio y Componentes Frontend (Angular 18+)

### 6.1 Servicio Frontend (`BandejaAtencionVrService`)

```typescript
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, of } from 'rxjs';
import { FiltroAtencionSolicitudRequest, PageResponse, SolicitudAtencionItem } from '../models/atencion-vr.models';

@Injectable({ providedIn: 'root' })
export class BandejaAtencionVrService {
  private http = inject(HttpClient);
  private apiUrl = '/api/v1/fija/gestion-vr/atencion-solicitudes';

  consultarSolicitudes(filtro: FiltroAtencionSolicitudRequest): Observable<PageResponse<SolicitudAtencionItem>> {
    // Validación previa en cliente (RN-FIJ-073)
    const tieneFiltros = Boolean(
      filtro.idJefatura ||
      filtro.idEmpresaColab ||
      filtro.fase ||
      filtro.tipoSolicitud ||
      filtro.estadoAtencion ||
      filtro.itemplan
    );

    if (!tieneFiltros) {
      return of({
        content: [],
        totalElements: 0,
        totalPages: 0,
        pageNumber: 0,
        pageSize: filtro.size
      });
    }

    return this.http.post<PageResponse<SolicitudAtencionItem>>(`${this.apiUrl}/consultar`, filtro);
  }
}
```

### 6.2 Componente Standalone (`BandejaAtencionSolicitudesComponent`)

```typescript
import { Component, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { BandejaAtencionVrService } from '../services/bandeja-atencion-vr.service';
import { SolicitudAtencionItem } from '../models/atencion-vr.models';

@Component({
  selector: 'app-bandeja-atencion-solicitudes',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './bandeja-atencion-solicitudes.component.html',
  styleUrls: ['./bandeja-atencion-solicitudes.component.css']
})
export class BandejaAtencionSolicitudesComponent implements OnInit {
  private fb = inject(FormBuilder);
  private atencionService = inject(BandejaAtencionVrService);

  filtroForm!: FormGroup;
  solicitudes = signal<SolicitudAtencionItem[]>([]);
  totalRegistros = signal<number>(0);
  cargando = signal<boolean>(false);
  esContratista = signal<boolean>(false);

  ngOnInit(): void {
    this.filtroForm = this.fb.group({
      idJefatura: [''],
      idEmpresaColab: [{ value: '', disabled: this.esContratista() }],
      fase: [2026],
      tipoSolicitud: [''],
      estadoAtencion: [''],
      itemplan: [''],
      page: [0],
      size: [15]
    });
  }

  onConsultar(): void {
    this.cargando.set(true);
    const formVal = this.filtroForm.getRawValue();

    this.atencionService.consultarSolicitudes(formVal).subscribe({
      next: (resp) => {
        this.solicitudes.set(resp.content);
        this.totalRegistros.set(resp.totalElements);
        this.cargando.set(false);
      },
      error: () => {
        this.cargando.set(false);
      }
    });
  }

  onAbrirDetalle(codigoSolicitud: string, itemplan: string): void {
    // Emite evento para apertura de modal HU-FIJ-216
  }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador (EECC / TDP)
    participant UI as Angular 18 (BandejaAtencion)
    participant GW as AWS API Gateway
    participant BE as Spring Boot (fija-gestion-vr)
    participant DB as Aurora PostgreSQL

    Note over Usuario,UI: 1. Acceso a /getBandejaAtencionSolicitud
    Usuario->>UI: Accede a la bandeja
    UI->>UI: Evalúa perfil EECC y fija cboEecc si aplica

    Note over Usuario,UI: 2. Consulta y Validación de Filtros
    Usuario->>UI: Clic en btnConsultar
    UI->>UI: Evalúa regla RN-FIJ-073 (¿Existen filtros?)
    alt Sin filtros seleccionados
        UI->>UI: No despacha petición al backend
        UI-->>Usuario: Muestra tabla vacía (No data available in table)
    else Con al menos un filtro activo
        UI->>GW: POST /api/v1/fija/gestion-vr/atencion-solicitudes/consultar
        GW->>GW: Valida token JWT y scope fija:vr:status:read
        GW->>BE: Forward petición
        BE->>DB: Consulta indexada sobre solicitud_vale_reserva
        DB-->>BE: Retorna dataset paginado
        BE-->>GW: 200 OK (PageResponse)
        GW-->>UI: 200 OK
        UI->>UI: Renderiza grilla de 12 columnas
        Usuario->>UI: Clic en botón llave inglesa (ACCIÓN)
        UI-->>Usuario: Dispara apertura de modal HU-FIJ-216
    end
```

---

## 8. Manejo de Errores, Excepciones y Resiliencia

| Código HTTP | Causa Raíz | Comportamiento en UI | Mensaje Oficial |
| :---: | :--- | :--- | :--- |
| `401` | Token JWT ausente o expirado. | Redirección a SSO institucional. | `MSG-FIJ-621` |
| `403` | Usuario sin scope `fija:vr:status:read`. | Bloqueo perimetral y vista de acceso denegado. | `MSG-FIJ-622` |
| `200 (Vacío)` | Búsqueda filtrada que no arroja registros coincidentes. | Limpia grilla y muestra mensaje informativo. | `MSG-FIJ-623` |
| `500` | Interrupción en Aurora PostgreSQL. | Muestra toast de error del servidor. | `MSG-FIJ-ERR-001` |

---

## 9. Observabilidad, Logging Estructurado y Métricas

```json
{
  "timestamp": "2026-11-30T17:08:00.120Z",
  "logLevel": "INFO",
  "service": "fija-gestion-vr-service",
  "traceId": "a1b2c3d4e5f60718293a4b5c6d7e8f90",
  "spanId": "1234567890abcdef",
  "eventType": "CONSULTA_BANDEJA_ATENCION_VR",
  "filtrosAplicados": {
    "fase": 2026,
    "estadoAtencion": "Atencion Parcial"
  },
  "totalRegistros": 42,
  "duracionMs": 48
}
```

---

## 10. Estrategia de Pruebas Automatizadas

### 10.1 Prueba Unitaria de Servicio (JUnit 5 + Mockito)

```java
@ExtendWith(MockitoExtension.class)
class BandejaAtencionVrServiceTest {

    @Mock private SolicitudValeReservaRepository repository;
    @InjectMocks private BandejaAtencionVrService service;

    @Test
    void consultar_SinFiltros_RetornaPaginaVaciaPorReglaVolumetria() {
        var req = new FiltroAtencionSolicitudRequest(null, null, null, null, null, null, 0, 15, "fechaAtencion", "DESC");
        var resp = service.consultar(req, null);

        assertTrue(resp.content().isEmpty());
        assertEquals(0, resp.totalElements());
        verify(repository, never()).findAll(any(Specification.class), any(Pageable.class));
    }
}
```

---

## 11. Matriz de Trazabilidad Técnica y Control de Versiones

| Componente Técnico | Ruta en Repositorio Cloud Target | Responsabilidad |
| :--- | :--- | :--- |
| **API Controller** | `com.telefonica.fija.gestionvr.web.BandejaAtencionVrController` | Exposición REST y verificación de scopes. |
| **Service Layer** | `com.telefonica.fija.gestionvr.service.BandejaAtencionVrService` | Lógica de filtrado y control de regla `RN-FIJ-073`. |
| **Repository** | `com.telefonica.fija.gestionvr.repository.SolicitudValeReservaRepository` | Consultas dinámicas indexadas con JPA Specification. |
| **Frontend Component** | `src/app/features/gestion-vr/components/bandeja-atencion-solicitudes.component.ts` | Interfaz reactiva de 12 columnas y controles de búsqueda. |

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Especificación técnica inicial para la consulta y filtrado en la Bandeja de Atención de Solicitudes VR (`HU-FIJ-215`). Inclusión de regla `RN-FIJ-073`, aislamiento multi-tenant para contratas, trazabilidad RPA y ordenamiento reactivo. |
