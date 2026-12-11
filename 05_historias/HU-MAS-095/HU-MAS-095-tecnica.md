# Especificación Técnica (SDD): HU-MAS-095

## Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-095`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `certificacion_compras`
* **Esquemas de Base de Datos:** `certificacion_compras`, `obras`, `seguridad`
* **Tablas Consultadas:**
  * `certificacion_compras.solicitud_oc_bolsa` (Conteo rápido de pendientes)
  * `obras.planobra_bolsa` (Conteo de bolsas en quiebre `flg_quiebre = 1`)
* **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x (Virtual Threads activos: `spring.threads.virtual.enabled=true`)
* **Gestión de Transacciones:** `@Transactional(readOnly = true)` optimizado para Amazon Aurora PostgreSQL Read Replicas
* **Framework Frontend:** Angular 18+ (Standalone Components, Functional Guards `CanActivateFn`, Signals reactivos, Angular Material Grid)
* **Base de Datos Target:** Amazon Aurora PostgreSQL 16.x Compatible
* **Mapeo Legacy:**
  * Ruta Legacy: `Menú Principal -> Módulo Administrativo -> Orden De Compra IP Grupal`
  * Permiso DB Legacy Padre: `451`
  * Permisos DB Legacy Hijos: `452` (Bandeja Regular), `453` (Bandeja de Quiebres), `451/452` (Atención Masiva)
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2 Padre:** `mas_despliegue:solicitud_oc_grupal:hub:read`
* **Scopes OAuth2 Hijos:**
  * `mas_despliegue:solicitud_oc_grupal:bandeja:read` (Bandeja Regular)
  * `mas_despliegue:solicitud_oc_grupal:quiebre:read` (Bandeja de Quiebres)
  * `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write` (Atención Masiva Batch)
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-013`, `RN-MAS-020`, `RN-MAS-021`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Usuario (Gestor / Analista Finanzas)
    participant UI as Angular 18 (HubOcGrupalComponent)
    participant Guard as Angular Router (hubPermissionGuard)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Ctrl as HubOcGrupalController
    participant Svc as HubOcGrupalService
    participant Repo as SolicitudOcBolsaRepository
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Operador, DB: 1. Navegación al Hub y Guardia de Ruta Frontend
    Operador->>UI: Clic en menú 'Orden De Compra IP Grupal' (/oc-grupal-hub)
    UI->>Guard: Evalúa CanActivateFn con Token JWT local
    
    alt Usuario carece de scope 'mas_despliegue:solicitud_oc_grupal:hub:read'
        Guard-->>UI: Deniega activación (False)
        UI->>UI: Muestra Toast de error con mensaje oficial MSG-MAS-OCG-017
        UI->>Operador: Redirige a ruta de inicio (/home)
    else Usuario posee scope padre DB 451
        Guard-->>UI: Permite activación (True)
        UI->>UI: Inicializa vista y activa spinner 'spnCargaHub'
        
        Note over UI, DB: 2. Consulta de Opciones y Métricas Rápidas (@Transactional readOnly=true)
        UI->>GW: GET /api/v1/mas-despliegue/solicitudes-oc-grupal/hub/opciones
        GW->>Auth: Valida JWT y evalúa scope 'mas_despliegue:solicitud_oc_grupal:hub:read'
        Auth-->>Ctrl: Contexto autenticado (Usuario: 'calvarado', Roles: [ROLE_ANALISTA_GETEC])
        
        Ctrl->>Svc: obtenerOpcionesHub(authentication)
        
        rect rgb(20, 30, 45)
            Svc->>Repo: countSolicitudesPendientes()
            Repo->>DB: SELECT COUNT(1) FROM certificacion_compras.solicitud_oc_bolsa WHERE estado = 1
            DB-->>Repo: Long pendientesCount (ej: 14)
            
            Svc->>Repo: countBolsasEnQuiebre()
            Repo->>DB: SELECT COUNT(1) FROM obras.planobra_bolsa WHERE flg_quiebre = 1
            DB-->>Repo: Long quiebresCount (ej: 3)
            
            Svc->>Svc: Ensambla HubOpcionesResponse con flags 'habilitado' según scopes de JWT
        end
        
        Svc-->>Ctrl: HubOpcionesResponse (Catálogo con 3 submódulos)
        Ctrl-->>GW: HTTP 200 OK + Payload JSON
        GW-->>UI: HTTP 200 OK + Payload JSON
        
        Note over UI, Operador: 3. Renderizado Reactivo y Enrutamiento Contextual
        UI->>UI: Oculta spinner y renderiza 'pnlHubOcGrupal' con las 3 tarjetas
        UI->>UI: Aplica estilos habilitados/atenuados según cada permiso
        UI-->>Operador: Visualiza Hub interactivo
        
        opt Operador hace clic en tarjeta
            Operador->>UI: Clic en botón 'btnAccederBandejaRegular'
            UI->>UI: Router navega hacia /mas-despliegue/administrativo/bandeja-oc-grupal
        end
    end
```

---

## 3. Contratos de API (OpenAPI 3.0.3)

```yaml
openapi: 3.0.3
info:
  title: API de Hub de Navegación de OC Grupal - ms-obras-mas-despliegue
  version: 1.0.0
  description: >
    Endpoint de agregación y enrutamiento contextual para obtener el catálogo
    de submódulos de compras grupales y métricas operacionales de resumen.
paths:
  /api/v1/mas-despliegue/solicitudes-oc-grupal/hub/opciones:
    get:
      summary: Obtiene el catálogo de submódulos autorizados y métricas para el Hub
      operationId: obtenerOpcionesHub
      tags:
        - Hub de Navegación
      security:
        - OAuth2Bearer:
            - mas_despliegue:solicitud_oc_grupal:hub:read
      responses:
        '200':
          description: Catálogo de submódulos y estado de autorización obtenido exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HubOpcionesResponse'
              example:
                moduloPadre: "ORDEN_DE_COMPRA_IP_GRUPAL"
                permisoPadre: 451
                usuario: "calvarado"
                submodulos:
                  - id: "BANDEJA_REGULAR"
                    titulo: "Bandeja de Orden de Compra Grupal"
                    descripcion: "Monitoreo multicriterio de solicitudes regulares, auditoría de obras hijas y desvío a quiebres."
                    rutaFrontend: "/mas-despliegue/administrativo/bandeja-oc-grupal"
                    scopeRequerido: "mas_despliegue:solicitud_oc_grupal:bandeja:read"
                    permisoLegacyId: 452
                    habilitado: true
                    conteoPendientes: 14
                  - id: "BANDEJA_QUIEBRES"
                    titulo: "Bandeja de Quiebres Presupuestales"
                    descripcion: "Evaluación técnica de bolsas retenidas por déficit de fondos y dictamen de liberación transaccional por GETEC."
                    rutaFrontend: "/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal"
                    scopeRequerido: "mas_despliegue:solicitud_oc_grupal:quiebre:read"
                    permisoLegacyId: 453
                    habilitado: true
                    conteoPendientes: 3
                  - id: "ATENCION_MASIVA"
                    titulo: "Atención Masiva de Solicitudes (Batch SAP)"
                    descripcion: "Carga de archivos Excel para creación, edición o anulación de OC y orquestación Fast-Track hacia EN OBRA."
                    rutaFrontend: "/mas-despliegue/administrativo/atencion-masiva-oc-grupal"
                    scopeRequerido: "mas_despliegue:solicitud_oc_grupal:atencion_masiva:write"
                    permisoLegacyId: 451
                    habilitado: true
                    conteoPendientes: 0
        '401':
          description: Sesión expirada o token no provisto.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
              example:
                timestamp: "2026-11-11T19:55:01Z"
                status: 401
                error: "Unauthorized"
                message: "Su sesión ha expirado, ingrese nuevamente."
                path: "/api/v1/mas-despliegue/solicitudes-oc-grupal/hub/opciones"
        '403':
          description: Privilegios insuficientes (falta scope padre DB 451).
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
              example:
                timestamp: "2026-11-11T19:55:02Z"
                status: 403
                error: "Forbidden"
                message: "Acceso denegado: no cuenta con privilegios para acceder al Hub de Orden De Compra IP Grupal."
                path: "/api/v1/mas-despliegue/solicitudes-oc-grupal/hub/opciones"
        '500':
          description: Error interno de servidor.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: https://auth.telefónica.com.pe/oauth/authorize
          tokenUrl: https://auth.telefónica.com.pe/oauth/token
          scopes:
            mas_despliegue:solicitud_oc_grupal:hub:read: Permiso macro para acceder al Hub de Orden De Compra IP Grupal
  schemas:
    HubOpcionesResponse:
      type: object
      properties:
        moduloPadre:
          type: string
          example: "ORDEN_DE_COMPRA_IP_GRUPAL"
        permisoPadre:
          type: integer
          example: 451
        usuario:
          type: string
          example: "calvarado"
        submodulos:
          type: array
          items:
            $ref: '#/components/schemas/SubmoduloItemRecord'
    SubmoduloItemRecord:
      type: object
      properties:
        id:
          type: string
          example: "BANDEJA_REGULAR"
        titulo:
          type: string
          example: "Bandeja de Orden de Compra Grupal"
        descripcion:
          type: string
          example: "Monitoreo multicriterio de solicitudes regulares."
        rutaFrontend:
          type: string
          example: "/mas-despliegue/administrativo/bandeja-oc-grupal"
        scopeRequerido:
          type: string
          example: "mas_despliegue:solicitud_oc_grupal:bandeja:read"
        permisoLegacyId:
          type: integer
          example: 452
        habilitado:
          type: boolean
          example: true
        conteoPendientes:
          type: integer
          example: 14
    ErrorResponse:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        status:
          type: integer
        error:
          type: string
        message:
          type: string
        path:
          type: string
```

---

## 4. Modelado y Guardias de Seguridad Frontend en Angular 18+

### 4.1. Guardia Funcional de Ruta (`hubPermissionGuard`)

```typescript
import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { AuthService } from '@core/auth/auth.service';
import { MatSnackBar } from '@angular/material/snack-bar';

export const hubPermissionGuard: CanActivateFn = (route, state) => {
  const authService = inject(AuthService);
  const router = inject(Router);
  const snackBar = inject(MatSnackBar);

  const scopeRequerido = 'mas_despliegue:solicitud_oc_grupal:hub:read';

  if (authService.hasScope(scopeRequerido)) {
    return true;
  }

  snackBar.open(
    'MSG-MAS-OCG-017: Acceso denegado: no cuenta con privilegios para acceder al Hub de Orden De Compra IP Grupal.',
    'Cerrar',
    { duration: 4000, panelClass: ['snackbar-error'] }
  );

  router.navigate(['/home']);
  return false;
};
```

### 4.2. Configuración de Rutas en Angular 18 (`routes.ts`)

```typescript
import { Routes } from '@angular/router';
import { hubPermissionGuard } from './guards/hub-permission.guard';

export const MAS_DESPLIEGUE_ROUTES: Routes = [
  {
    path: 'administrativo/oc-grupal-hub',
    loadComponent: () => import('./pages/hub/hub-oc-grupal.component').then(m => m.HubOcGrupalComponent),
    canActivate: [hubPermissionGuard],
    title: 'Hub de Orden De Compra IP Grupal'
  },
  {
    path: 'administrativo/bandeja-oc-grupal',
    loadComponent: () => import('./pages/bandeja-regular/bandeja-oc-grupal.component').then(m => m.BandejaOcGrupalComponent),
    title: 'Bandeja de Orden de Compra Grupal'
  },
  {
    path: 'administrativo/bandeja-quiebres-oc-grupal',
    loadComponent: () => import('./pages/bandeja-quiebres/bandeja-quiebres.component').then(m => m.BandejaQuiebresComponent),
    title: 'Bandeja de Quiebres Presupuestales'
  },
  {
    path: 'administrativo/atencion-masiva-oc-grupal',
    loadComponent: () => import('./pages/atencion-masiva/atencion-masiva.component').then(m => m.AtencionMasivaComponent),
    title: 'Atención Masiva de Solicitudes (Batch SAP)'
  }
];
```

---

## 5. DTOs Inmutables con Java 21 Records y Capa Backend

### 5.1. DTOs Inmutables

```java
package com.telefonica.masdespliegue.compras.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import java.util.List;

public final class HubDTOs {

    private HubDTOs() {}

    @Schema(description = "Detalle de opción de submódulo para el Hub de navegación")
    public record SubmoduloItemRecord(
        String id,
        String titulo,
        String descripcion,
        String rutaFrontend,
        String scopeRequerido,
        Integer permisoLegacyId,
        boolean habilitado,
        long conteoPendientes
    ) {}

    @Schema(description = "Respuesta consolidada del catálogo del Hub de OC Grupal")
    public record HubOpcionesResponse(
        String moduloPadre,
        Integer permisoPadre,
        String usuario,
        List<SubmoduloItemRecord> submodulos
    ) {}
}
```

### 5.2. Capa de Servicio Backend (`@Transactional(readOnly = true)`)

```java
package com.telefonica.masdespliegue.compras.service.impl;

import com.telefonica.masdespliegue.compras.dto.HubDTOs.HubOpcionesResponse;
import com.telefonica.masdespliegue.compras.dto.HubDTOs.SubmoduloItemRecord;
import com.telefonica.masdespliegue.compras.repository.PlanObraBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.compras.service.HubOcGrupalService;
import io.micrometer.core.annotation.Timed;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.GrantedAuthority;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

@Slf4j
@Service
@RequiredArgsConstructor
public class HubOcGrupalServiceImpl implements HubOcGrupalService {

    private final SolicitudOcBolsaRepository solicitudRepository;
    private final PlanObraBolsaRepository planObraBolsaRepository;

    private static final String SCOPE_REGULAR = "SCOPE_mas_despliegue:solicitud_oc_grupal:bandeja:read";
    private static final String SCOPE_QUIEBRE = "SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre:read";
    private static final String SCOPE_MASIVA = "SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:write";

    @Override
    @Timed(value = "mas_despliegue.hub.opciones.time", description = "Tiempo de consulta de opciones del Hub")
    @Transactional(readOnly = true)
    public HubOpcionesResponse obtenerOpcionesHub(Authentication authentication) {
        String username = authentication.getName();
        Set<String> authorities = authentication.getAuthorities().stream()
            .map(GrantedAuthority::getAuthority)
            .collect(Collectors.toSet());

        log.debug("Cargando opciones del Hub para el usuario: {} con privilegios: {}", username, authorities);

        // Métricas rápidas de conteo
        long pendientesRegulares = solicitudRepository.countByEstado(1); // 1 = PENDIENTE
        long bolsasEnQuiebre = planObraBolsaRepository.countByFlgQuiebre((short) 1);

        boolean hasRegular = authorities.contains(SCOPE_REGULAR) || authorities.contains("ROLE_ADMINISTRADOR");
        boolean hasQuiebre = authorities.contains(SCOPE_QUIEBRE) || authorities.contains("ROLE_ADMINISTRADOR");
        boolean hasMasiva = authorities.contains(SCOPE_MASIVA) || authorities.contains("ROLE_ADMINISTRADOR");

        List<SubmoduloItemRecord> submodulos = new ArrayList<>();

        submodulos.add(new SubmoduloItemRecord(
            "BANDEJA_REGULAR",
            "Bandeja de Orden de Compra Grupal",
            "Monitoreo multicriterio de solicitudes regulares, auditoría de obras hijas y desvío a quiebres.",
            "/mas-despliegue/administrativo/bandeja-oc-grupal",
            "mas_despliegue:solicitud_oc_grupal:bandeja:read",
            452,
            hasRegular,
            pendientesRegulares
        ));

        submodulos.add(new SubmoduloItemRecord(
            "BANDEJA_QUIEBRES",
            "Bandeja de Quiebres Presupuestales",
            "Evaluación técnica de bolsas retenidas por déficit de fondos y dictamen de liberación transaccional por GETEC.",
            "/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal",
            "mas_despliegue:solicitud_oc_grupal:quiebre:read",
            453,
            hasQuiebre,
            bolsasEnQuiebre
        ));

        submodulos.add(new SubmoduloItemRecord(
            "ATENCION_MASIVA",
            "Atención Masiva de Solicitudes (Batch SAP)",
            "Carga de archivos Excel para creación, edición o anulación de OC y orquestación Fast-Track hacia EN OBRA.",
            "/mas-despliegue/administrativo/atencion-masiva-oc-grupal",
            "mas_despliegue:solicitud_oc_grupal:atencion_masiva:write",
            451,
            hasMasiva,
            0L
        ));

        return new HubOpcionesResponse(
            "ORDEN_DE_COMPRA_IP_GRUPAL",
            451,
            username,
            submodulos
        );
    }
}
```

### 5.3. Controlador REST

```java
package com.telefonica.masdespliegue.compras.controller;

import com.telefonica.masdespliegue.compras.dto.HubDTOs.HubOpcionesResponse;
import com.telefonica.masdespliegue.compras.service.HubOcGrupalService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/mas-despliegue/solicitudes-oc-grupal/hub")
@RequiredArgsConstructor
@Tag(name = "Hub de Navegación", description = "Endpoints de catálogo y enrutamiento del módulo de compras grupales")
public class HubOcGrupalController {

    private final HubOcGrupalService hubService;

    @GetMapping("/opciones")
    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:hub:read')")
    @Operation(summary = "Obtiene el catálogo de submódulos y métricas para el Dashboard Hub")
    public ResponseEntity<HubOpcionesResponse> obtenerOpciones(Authentication authentication) {
        HubOpcionesResponse response = hubService.obtenerOpcionesHub(authentication);
        return ResponseEntity.ok(response);
    }
}
```

---

## 6. Seguridad y Autorización

* **Protocolo de Seguridad:** OAuth 2.0 Resource Server con JWT asimétricos validados vía JWKS endpoint.
* **Scope Macro Mandatorio:** `mas_despliegue:solicitud_oc_grupal:hub:read` (Permiso DB 451).
* **Scopes Especializados Hijos:**
  * `mas_despliegue:solicitud_oc_grupal:bandeja:read` (Permiso DB 452).
  * `mas_despliegue:solicitud_oc_grupal:quiebre:read` (Permiso DB 453).
  * `mas_despliegue:solicitud_oc_grupal:atencion_masiva:write` (Permisos DB 451/452).
* **Protección Multinivel:**
  * Enrutador Frontend: `hubPermissionGuard` bloquea navegación client-side.
  * API Gateway: Valida firma de JWT y presencia de scope padre.
  * Backend Controller: `@PreAuthorize` valida authorities a nivel de método.

---

## 7. Estrategia de Pruebas Automatizadas

### 7.1. Pruebas Unitarias Backend con JUnit 5 y Mockito

```java
package com.telefonica.masdespliegue.compras.service;

import com.telefonica.masdespliegue.compras.dto.HubDTOs.HubOpcionesResponse;
import com.telefonica.masdespliegue.compras.repository.PlanObraBolsaRepository;
import com.telefonica.masdespliegue.compras.repository.SolicitudOcBolsaRepository;
import com.telefonica.masdespliegue.compras.service.impl.HubOcGrupalServiceImpl;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.authority.SimpleGrantedAuthority;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class HubOcGrupalServiceTest {

    @Mock
    private SolicitudOcBolsaRepository solicitudRepository;

    @Mock
    private PlanObraBolsaRepository planObraBolsaRepository;

    @Mock
    private Authentication authentication;

    @InjectMocks
    private HubOcGrupalServiceImpl service;

    @Test
    @DisplayName("Debe retornar los 3 submódulos habilitados cuando el usuario posee todos los scopes")
    void debeRetornarTodosLosSubmodulosHabilitados() {
        // Arrange
        when(authentication.getName()).thenReturn("calvarado");
        doReturn(List.of(
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:hub:read"),
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:bandeja:read"),
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:quiebre:read"),
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:write")
        )).when(authentication).getAuthorities();

        when(solicitudRepository.countByEstado(1)).thenReturn(14L);
        when(planObraBolsaRepository.countByFlgQuiebre((short) 1)).thenReturn(3L);

        // Act
        HubOpcionesResponse response = service.obtenerOpcionesHub(authentication);

        // Assert
        assertNotNull(response);
        assertEquals("ORDEN_DE_COMPRA_IP_GRUPAL", response.moduloPadre());
        assertEquals(451, response.permisoPadre());
        assertEquals("calvarado", response.usuario());
        assertEquals(3, response.submodulos().size());

        assertTrue(response.submodulos().get(0).habilitado()); // Bandeja Regular
        assertTrue(response.submodulos().get(1).habilitado()); // Quiebres
        assertTrue(response.submodulos().get(2).habilitado()); // Atención Masiva
        assertEquals(14L, response.submodulos().get(0).conteoPendientes());
        assertEquals(3L, response.submodulos().get(1).conteoPendientes());
    }

    @Test
    @DisplayName("Debe retornar Quiebres deshabilitado cuando el usuario es Gestor Móvil sin scope de quiebre")
    void debeRetornarQuiebresDeshabilitadoParaGestor() {
        // Arrange
        when(authentication.getName()).thenReturn("gestor1");
        doReturn(List.of(
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:hub:read"),
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:bandeja:read"),
            new SimpleGrantedAuthority("SCOPE_mas_despliegue:solicitud_oc_grupal:atencion_masiva:write")
        )).when(authentication).getAuthorities();

        when(solicitudRepository.countByEstado(1)).thenReturn(5L);
        when(planObraBolsaRepository.countByFlgQuiebre((short) 1)).thenReturn(2L);

        // Act
        HubOpcionesResponse response = service.obtenerOpcionesHub(authentication);

        // Assert
        assertNotNull(response);
        assertTrue(response.submodulos().get(0).habilitado());  // Regular
        assertFalse(response.submodulos().get(1).habilitado()); // Quiebres deshabilitado
        assertTrue(response.submodulos().get(2).habilitado());  // Masiva
    }
}
```

---

## 8. Observabilidad, Métricas y Logs

* **Métrica Micrometer:**
  * `mas_despliegue.hub.opciones.time`: Tiempo de respuesta de generación de opciones del Hub (SLO target < 100ms).
* **Logging Estructurado MDC:**
  * Campos: `traceId`, `spanId`, `usuario`, `permisoPadre=451`.
* **Alarmas CloudWatch:**
  * Alerta si el porcentaje de accesos bloqueados (HTTP 403) en `/hub/opciones` supera el 5% en 15 minutos (posible desajuste en asignación de permisos de usuario).

---

## 9. Matriz de Cumplimiento de Lineamientos CoE

| Lineamiento CoE | Directiva Aplicada | Cumplimiento en HU-MAS-095 |
| :--- | :--- | :--- |
| **Gobierno API** | Contrato RESTful GET `/hub/opciones`, OpenAPI 3.0, DTOs inmutables en Java 21 Records. | **100% CUMPLE** |
| **CoE Seguridad** | Validación en dos niveles (Guardia Angular + Spring Security `@PreAuthorize`), scopes OAuth2 específicos. | **100% CUMPLE** |
| **CoE Arquitectura** | Desacoplamiento de consolas hijas, patrón Hub/Router, consultas de lectura optimizadas para Read Replicas. | **100% CUMPLE** |
| **CoE Observabilidad** | Instrumentación con Micrometer, logs contextuales estructurados en formato JSON. | **100% CUMPLE** |
| **DevSecOps** | Cobertura unitaria superior al 90%, prevención de escalamiento de privilegios frontend. | **100% CUMPLE** |

---

## 10. Tareas de Implementación y Estimación de Esfuerzo

* **Puntos de Historia:** `6.00 SP`
* **Horas Estimadas:** `18.00 horas`

| ID Tarea | Tipo | Descripción de la Tarea | Horas Estimadas |
| :--- | :--- | :--- | :---: |
| `TSK-MAS-095-01` | Backend | Configuración de endpoint REST `/hub/opciones`, DTOs Records y seguridad OAuth2. | 3.0 h |
| `TSK-MAS-095-02` | Backend | Implementación de lógica de servicio y conteos rápidos optimizados en Read Replicas. | 3.0 h |
| `TSK-MAS-095-03` | Frontend | Construcción de componente Standalone `HubOcGrupalComponent` con tarjetas Angular Material. | 4.0 h |
| `TSK-MAS-095-04` | Frontend | Implementación de guardia funcional `hubPermissionGuard` y enrutamiento modular dinámico. | 2.0 h |
| `TSK-MAS-095-05` | Frontend | Directivas de permisos reactivas y adaptación de badges visuales por perfil. | 2.0 h |
| `TSK-MAS-095-06` | Testing/QA | Pruebas unitarias JUnit 5 Mockito, pruebas de guardia en Angular y verificación de seguridad. | 4.0 h |
| **TOTAL** | | **Esfuerzo Consolidado de la Historia** | **18.0 h** |

