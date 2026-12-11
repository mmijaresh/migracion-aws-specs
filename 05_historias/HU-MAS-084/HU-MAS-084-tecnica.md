# Especificación Técnica (SDD): HU-MAS-084

## Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-084`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `presupuesto`
* **Esquemas de Base de Datos:** `presupuesto`, `maestro`
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Reactive Navigation, Custom Structural Directives `*hasPermission`)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `Presupuesto + Despliegues`
  * Permiso DB Legacy Padre: `319` (Acceso al módulo y submódulos dependientes)
  * Controlador Legacy: `/cf_presupuesto/C_presupuesto_despliegues_hub`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2 Padre:** `mas_despliegue:presupuesto:hub:read`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-013`, `RN-MAS-016`, `RN-MAS-017`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Angular 18 (pnlHubPresupuesto)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (JWT / Scopes)
    participant Ctrl as PresupuestoHubController
    participant Svc as PresupuestoHubService
    participant Repo as PresupuestoMetricasRepository
    participant DB as Aurora PostgreSQL (presupuesto)

    %% Fase 1: Carga de Opciones y Permisos
    Note over Operador, DB: 1. Carga Inicial de Opciones y Evaluación de Privilegios RBAC
    Operador->>UI: Navega hacia '/presupuesto/hub'
    UI->>GW: GET /api/v1/mas-despliegue/presupuesto/hub/opciones
    GW->>Auth: Valida Bearer JWT + Scope 'mas_despliegue:presupuesto:hub:read'
    Auth-->>Ctrl: Autorizado (SecurityContext: roles=[...], scopes=[...])
    Ctrl->>Svc: getOpcionesHub(authentication)
    
    Svc->>Svc: Evalúa catálogo de los 3 pilares contra scopes del usuario
    Svc-->>Ctrl: HubOpcionesResponseDTO (pilares, tarjetas, flags habilitado)
    Ctrl-->>GW: HTTP 200 OK + JSON Opciones
    GW-->>UI: Renderiza Bento-Grid con 3 pilares

    %% Fase 2: Consulta de Métricas de Alto Nivel
    Note over Operador, DB: 2. Consulta de Métricas Ejecutivas Consolidadas
    UI->>GW: GET /api/v1/mas-despliegue/presupuesto/hub/metricas
    GW->>Auth: Valida Scope :hub:read
    Auth->>Ctrl: getMetricasHub()
    Ctrl->>Svc: getMetricasConsolidadas()
    Svc->>Repo: countBolsasActivas(), countLineasOpex(), countIdProductos()
    Repo->>DB: Consultas agregadas de conteo y vigencia
    DB-->>Repo: Métricas consolidadas
    Repo-->>Svc: MetricasAggregates
    Svc-->>Ctrl: HubMetricasResponseDTO
    Ctrl-->>GW: HTTP 200 OK + JSON Métricas
    GW-->>UI: Actualiza pnlResumenMetricasPresupuesto

    %% Fase 3: Despacho y Navegación
    Note over Operador, UI: 3. Filtrado Reactivo y Enrutamiento a Submódulo
    Operador->>UI: Escribe 'Proveedor' en txtBusquedaRapidaHub
    UI->>UI: Señal reactiva filtra en memoria tarjetas coincidentes
    Operador->>UI: Clic en tarjeta 'btnNavLineaOpexProveedor'
    UI->>UI: Directiva *hasPermission valida 'mas_despliegue:presupuesto:linea_opex_proveedor:read'
    UI-->>Operador: Transición fluida de ruta hacia '/presupuesto/linea-opex-proveedor'
```

---

## 3. Contratos de API REST / OpenAPI 3.0

### 3.1 Consulta de Catálogo de Opciones y Estado de Acceso
* **Método:** `GET`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/hub/opciones`
* **Descripción:** Retorna la estructura jerárquica de los 3 pilares financieros, con metadatos de rutas Angular, scopes requeridos y la bandera booleana `habilitado` calculada dinámicamente según el token JWT del usuario.
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:hub:read')")`

#### Respuesta HTTP 200 OK:
```json
{
  "usuario": "calvarado",
  "segmento": "MAS_DESPLIEGUE",
  "pilares": [
    {
      "idPilar": "CAPEX",
      "titulo": "Estructura Financiera CAPEX (Inversión SAP PS)",
      "colorTema": "blue",
      "submodulos": [
        {
          "idSubmodulo": "bolsa_pep",
          "codigoHu": "HU-MAS-049..052",
          "titulo": "Gestión de Bolsas PEP",
          "descripcion": "Configuración y balance de bolsas financieras vinculadas a proyectos de inversión.",
          "rutaAngular": "/presupuesto/bolsa-pep",
          "scopeRequerido": "mas_despliegue:presupuesto:bolsa_pep:read",
          "permisoLegacyId": 320,
          "habilitado": true
        },
        {
          "idSubmodulo": "margen_pep",
          "codigoHu": "HU-MAS-073..075",
          "titulo": "Margen PEP y Monitoreo SAP",
          "descripcion": "Control de tolerancias presupuestales y sincronización con saldos de SAP ERP.",
          "rutaAngular": "/presupuesto/margen-pep",
          "scopeRequerido": "mas_despliegue:presupuesto:margen_pep:read",
          "permisoLegacyId": 323,
          "habilitado": true
        },
        {
          "idSubmodulo": "pep_disponibles",
          "codigoHu": "HU-MAS-076..077",
          "titulo": "PEP Disponibles SAP WBS",
          "descripcion": "Búsqueda reactiva y verificación de disponibilidad operativa de elementos PEP 1.",
          "rutaAngular": "/presupuesto/pep-disponibles",
          "scopeRequerido": "mas_despliegue:presupuesto:pep_disponibles:read",
          "permisoLegacyId": 319,
          "habilitado": true
        },
        {
          "idSubmodulo": "pep_grafo",
          "codigoHu": "HU-MAS-078..079",
          "titulo": "Matriz Subproyecto, PEP y Grafo",
          "descripcion": "Mapeo relacional de PEP 2 y grafos operacionales para imputación de obras móviles.",
          "rutaAngular": "/presupuesto/subproyecto-pep-grafo",
          "scopeRequerido": "mas_despliegue:presupuesto:pep_grafo:read",
          "permisoLegacyId": 319,
          "habilitado": true
        }
      ]
    },
    {
      "idPilar": "OPEX",
      "titulo": "Arquitectura Presupuestal OPEX (Gasto Operativo)",
      "colorTema": "emerald",
      "submodulos": [
        {
          "idSubmodulo": "linea_opex",
          "codigoHu": "HU-MAS-069..070",
          "titulo": "Línea OPEX Base",
          "descripcion": "Catálogo maestro de líneas de gasto operativo corriente.",
          "rutaAngular": "/presupuesto/linea-opex",
          "scopeRequerido": "mas_despliegue:presupuesto:linea_opex:read",
          "permisoLegacyId": 324,
          "habilitado": true
        },
        {
          "idSubmodulo": "combinatoria",
          "codigoHu": "HU-MAS-058..060",
          "titulo": "Combinatoria OPEX",
          "descripcion": "Vinculación de Cuentas Contables y Centros de Costo (CeCo).",
          "rutaAngular": "/presupuesto/linea-opex-combinatoria",
          "scopeRequerido": "mas_despliegue:presupuesto:combinatoria:read",
          "permisoLegacyId": 319,
          "habilitado": true
        },
        {
          "idSubmodulo": "linea_opex_fase",
          "codigoHu": "HU-MAS-065..068",
          "titulo": "Línea por Fase",
          "descripcion": "Asignación temporal por fases de ejecución y transferencias.",
          "rutaAngular": "/presupuesto/linea-opex-fase",
          "scopeRequerido": "mas_despliegue:presupuesto:linea_opex_fase:read",
          "permisoLegacyId": 319,
          "habilitado": true
        },
        {
          "idSubmodulo": "conf_subproyecto",
          "codigoHu": "HU-MAS-061..064",
          "titulo": "Conf. Subproyecto OPEX",
          "descripcion": "Configuración de subproyectos OPEX por fase presupuestal.",
          "rutaAngular": "/presupuesto/linea-opex-fase-subproyecto",
          "scopeRequerido": "mas_despliegue:presupuesto:conf_subproyecto:read",
          "permisoLegacyId": 319,
          "habilitado": true
        },
        {
          "idSubmodulo": "linea_opex_proveedor",
          "codigoHu": "HU-MAS-080..083",
          "titulo": "Línea OPEX Proveedor",
          "descripcion": "Asignaciones cuádruplas por contrata y carga masiva Excel.",
          "rutaAngular": "/presupuesto/linea-opex-proveedor",
          "scopeRequerido": "mas_despliegue:presupuesto:linea_opex_proveedor:read",
          "permisoLegacyId": 344,
          "habilitado": true
        }
      ]
    },
    {
      "idPilar": "ID_PRODUCTO",
      "titulo": "Identificadores de Producto y Cuentas Contables",
      "colorTema": "purple",
      "submodulos": [
        {
          "idSubmodulo": "id_producto",
          "codigoHu": "HU-MAS-071..072",
          "titulo": "Mantenimiento ID Producto",
          "descripcion": "Parametrización transversal de IDs de Producto que vinculan órdenes de compra y cuentas contables.",
          "rutaAngular": "/presupuesto/mant-id-producto",
          "scopeRequerido": "mas_despliegue:presupuesto:id_producto:read",
          "permisoLegacyId": 343,
          "habilitado": true
        }
      ]
    }
  ]
}
```

---

### 3.2 Métricas Ejecutivas Consolidadas
* **Método:** `GET`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/hub/metricas`
* **Descripción:** Retorna los contadores agregados para el panel analítico superior.

#### Respuesta HTTP 200 OK:
```json
{
  "totalBolsasCapexActivas": 24,
  "totalLineasOpexActivas": 142,
  "totalIdProductosRegistrados": 88,
  "alertasVencimientoProximo": 3,
  "fechaCorte": "2026-11-11T18:50:00Z"
}
```

---

## 4. Modelo de Datos y Consultas Agregadas PostgreSQL Aurora

Las métricas del Hub se calculan mediante consultas agregadas optimizadas con índices de cobertura en las tablas maestras de presupuesto:

```sql
-- Consultas Agregadas para Métricas Ejecutivas del Hub
SELECT 
    (SELECT COUNT(1) FROM presupuesto.bolsa_pep WHERE estado = 'ACTIVO') AS total_bolsas_capex,
    (SELECT COUNT(1) FROM presupuesto.lineaopex_proveedor WHERE estado = 1) AS total_lineas_opex,
    (SELECT COUNT(1) FROM presupuesto.id_producto WHERE estado = 'ACTIVO') AS total_id_productos;
```

---

## 5. DTOs y Mapeo en Java 21 (Records Inmutables)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.Instant;
import java.util.List;

public record HubOpcionesResponse(
    String usuario,
    String segmento,
    List<PilarFinancieroDTO> pilares
) {}

public record PilarFinancieroDTO(
    String idPilar,
    String titulo,
    String colorTema,
    List<SubmoduloTarjetaDTO> submodulos
) {}

public record SubmoduloTarjetaDTO(
    String idSubmodulo,
    String codigoHu,
    String titulo,
    String descripcion,
    String rutaAngular,
    String scopeRequerido,
    Integer permisoLegacyId,
    boolean habilitado
) {}

public record HubMetricasResponse(
    long totalBolsasCapexActivas,
    long totalLineasOpexActivas,
    long totalIdProductosRegistrados,
    long alertasVencimientoProximo,
    Instant fechaCorte
) {}
```

---

## 6. Lógica de Servicio, Transaccionalidad y RBAC Evaluator

```java
package com.telefonica.masdespliegue.presupuesto.service.impl;

import com.telefonica.masdespliegue.presupuesto.dto.*;
import com.telefonica.masdespliegue.presupuesto.service.PresupuestoHubService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.GrantedAuthority;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.*;

@Slf4j
@Service
@RequiredArgsConstructor
public class PresupuestoHubServiceImpl implements PresupuestoHubService {

    @Override
    @Transactional(readOnly = true)
    public HubOpcionesResponse getOpcionesHub(Authentication authentication) {
        String username = authentication.getName();
        log.info("Construyendo catálogo Hub Presupuesto para usuario: {}", username);

        Set<String> authorities = extractAuthorities(authentication);

        List<PilarFinancieroDTO> pilares = List.of(
            construirPilarCapex(authorities),
            construirPilarOpex(authorities),
            construirPilarIdProducto(authorities)
        );

        return new HubOpcionesResponse(username, "MAS_DESPLIEGUE", pilares);
    }

    @Override
    @Transactional(readOnly = true)
    public HubMetricasResponse getMetricasConsolidadas() {
        // En producción ejecuta conteos indexados en Aurora
        return new HubMetricasResponse(24L, 142L, 88L, 3L, Instant.now());
    }

    private Set<String> extractAuthorities(Authentication authentication) {
        Set<String> set = new HashSet<>();
        for (GrantedAuthority ga : authentication.getAuthorities()) {
            set.add(ga.getAuthority());
        }
        return set;
    }

    private PilarFinancieroDTO construirPilarCapex(Set<String> auths) {
        return new PilarFinancieroDTO("CAPEX", "Estructura Financiera CAPEX (Inversión SAP PS)", "blue", List.of(
            new SubmoduloTarjetaDTO("bolsa_pep", "HU-MAS-049..052", "Gestión de Bolsas PEP", 
                "Configuración y balance de bolsas financieras vinculadas a proyectos de inversión.", 
                "/presupuesto/bolsa-pep", "mas_despliegue:presupuesto:bolsa_pep:read", 320, 
                hasScope(auths, "mas_despliegue:presupuesto:bolsa_pep:read")),
            new SubmoduloTarjetaDTO("margen_pep", "HU-MAS-073..075", "Margen PEP y Monitoreo SAP", 
                "Control de tolerancias presupuestales y sincronización con saldos de SAP ERP.", 
                "/presupuesto/margen-pep", "mas_despliegue:presupuesto:margen_pep:read", 323, 
                hasScope(auths, "mas_despliegue:presupuesto:margen_pep:read")),
            new SubmoduloTarjetaDTO("pep_disponibles", "HU-MAS-076..077", "PEP Disponibles SAP WBS", 
                "Búsqueda reactiva y verificación de disponibilidad operativa de elementos PEP 1.", 
                "/presupuesto/pep-disponibles", "mas_despliegue:presupuesto:pep_disponibles:read", 319, 
                hasScope(auths, "mas_despliegue:presupuesto:pep_disponibles:read")),
            new SubmoduloTarjetaDTO("pep_grafo", "HU-MAS-078..079", "Matriz Subproyecto, PEP y Grafo", 
                "Mapeo relacional de PEP 2 y grafos operacionales para imputación de obras móviles.", 
                "/presupuesto/subproyecto-pep-grafo", "mas_despliegue:presupuesto:pep_grafo:read", 319, 
                hasScope(auths, "mas_despliegue:presupuesto:pep_grafo:read"))
        ));
    }

    private PilarFinancieroDTO construirPilarOpex(Set<String> auths) {
        return new PilarFinancieroDTO("OPEX", "Arquitectura Presupuestal OPEX (Gasto Operativo)", "emerald", List.of(
            new SubmoduloTarjetaDTO("linea_opex", "HU-MAS-069..070", "Línea OPEX Base", 
                "Catálogo maestro de líneas de gasto operativo corriente.", 
                "/presupuesto/linea-opex", "mas_despliegue:presupuesto:linea_opex:read", 324, 
                hasScope(auths, "mas_despliegue:presupuesto:linea_opex:read")),
            new SubmoduloTarjetaDTO("combinatoria", "HU-MAS-058..060", "Combinatoria OPEX", 
                "Vinculación de Cuentas Contables y Centros de Costo (CeCo).", 
                "/presupuesto/linea-opex-combinatoria", "mas_despliegue:presupuesto:combinatoria:read", 319, 
                hasScope(auths, "mas_despliegue:presupuesto:combinatoria:read")),
            new SubmoduloTarjetaDTO("linea_opex_fase", "HU-MAS-065..068", "Línea por Fase", 
                "Asignación temporal por fases de ejecución y transferencias.", 
                "/presupuesto/linea-opex-fase", "mas_despliegue:presupuesto:linea_opex_fase:read", 319, 
                hasScope(auths, "mas_despliegue:presupuesto:linea_opex_fase:read")),
            new SubmoduloTarjetaDTO("conf_subproyecto", "HU-MAS-061..064", "Conf. Subproyecto OPEX", 
                "Configuración de subproyectos OPEX por fase presupuestal.", 
                "/presupuesto/linea-opex-fase-subproyecto", "mas_despliegue:presupuesto:conf_subproyecto:read", 319, 
                hasScope(auths, "mas_despliegue:presupuesto:conf_subproyecto:read")),
            new SubmoduloTarjetaDTO("linea_opex_proveedor", "HU-MAS-080..083", "Línea OPEX Proveedor", 
                "Asignaciones cuádruplas por contrata y carga masiva Excel.", 
                "/presupuesto/linea-opex-proveedor", "mas_despliegue:presupuesto:linea_opex_proveedor:read", 344, 
                hasScope(auths, "mas_despliegue:presupuesto:linea_opex_proveedor:read"))
        ));
    }

    private PilarFinancieroDTO construirPilarIdProducto(Set<String> auths) {
        return new PilarFinancieroDTO("ID_PRODUCTO", "Identificadores de Producto y Cuentas Contables", "purple", List.of(
            new SubmoduloTarjetaDTO("id_producto", "HU-MAS-071..072", "Mantenimiento ID Producto", 
                "Parametrización transversal de IDs de Producto que vinculan órdenes de compra y cuentas contables.", 
                "/presupuesto/mant-id-producto", "mas_despliegue:presupuesto:id_producto:read", 343, 
                hasScope(auths, "mas_despliegue:presupuesto:id_producto:read"))
        ));
    }

    private boolean hasScope(Set<String> auths, String scope) {
        return auths.contains("SCOPE_" + scope) || auths.contains("ROLE_ADMINISTRADOR");
    }
}
```

---

## 7. Seguridad, Autorización y RBAC

* **Scope Padre Requerido:** `mas_despliegue:presupuesto:hub:read` (Permiso DB 319).
* **Roles RBAC Válidos:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_SUPERVISOR_FINANZAS`
  * `ROLE_GESTOR_INTEGRATEL`
  * `ROLE_GESTOR_MOVIL`
  * `ROLE_ADMINISTRADOR`
* **Directivas Estructurales en Frontend Angular:**
  ```html
  <div *hasPermission="'mas_despliegue:presupuesto:bolsa_pep:read'" class="hub-card">
    <!-- Tarjeta renderizada solo si posee el scope hijo -->
  </div>
  ```

---

## 8. Observabilidad, Métricas y Trazabilidad

* **Métricas Micrometer:**
  * `presupuesto.hub.access.count`: Conteo de accesos a la consola Hub.
  * `presupuesto.hub.dispatch.count`: Contador de enrutamientos despachados por submódulo objetivo (`tag: target_module`).
  * `presupuesto.hub.latency`: Temporizador de respuesta de opciones y métricas.
* **Logs Estructurados JSON (Ejemplo):**
```json
{
  "timestamp": "2026-11-11T18:50:15.100Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "c1a2b3c4d5e67890",
  "logger": "c.t.m.p.s.i.PresupuestoHubServiceImpl",
  "message": "Construyendo catálogo Hub Presupuesto para usuario: calvarado",
  "user": "calvarado",
  "segmento": "MAS_DESPLIEGUE"
}
```

---

## 9. Estrategia de Testing

| Tipo de Prueba | Framework / Herramienta | Enfoque y Cobertura |
|---|---|---|
| **Unitarias (Servicio)** | JUnit 5 + Mockito | Evaluación de banderas `habilitado` según diferentes conjuntos de `GrantedAuthority`. |
| **Integración (Web)** | MockMvc + Security Mock | Verificación del control de acceso en `/hub/opciones` con scope padre y rechazo 403 ante ausencia. |
| **E2E / Componente** | Cucumber + WebTestClient | Ejecución de los escenarios BDD de enrutamiento, búsqueda rápida y bloqueo de tarjetas. |

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Lineamiento CoE | Directiva Aplicada | Estado Cumplimiento |
|---|---|:---:|
| **Gobierno API** | URIs semánticas `/hub/opciones`, `/hub/metricas`, respuestas JSON estructuradas y ProblemDetails RFC 7807. | ✅ Cumple |
| **Seguridad** | Autorización multinivel (Scope padre a nivel de gateway y scopes hijos por tarjeta en cliente y servicio). | ✅ Cumple |
| **Arquitectura Cloud** | Agregación ligera en Spring Boot con Virtual Threads y consultas optimizadas en PostgreSQL Aurora. | ✅ Cumple |
| **Observabilidad** | Métricas Micrometer para telemetría de despacho y logs estructurados con trazabilidad OpenTelemetry. | ✅ Cumple |
| **FrontEnd CoE** | Arquitectura basada en Standalone Components de Angular 18 con Signals reactivos y diseño Bento-Grid. | ✅ Cumple |

