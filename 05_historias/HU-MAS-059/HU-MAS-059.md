---
id: "HU-MAS-059"
title: "Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  endpoint: "/ajaxSaveOpexCombinatoria"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / MatDialog Modal)"
  backend: "Genesis / Spring Boot 3.3 (Java 21 LTS)"
  database: "Amazon Aurora PostgreSQL 16.x Multi-AZ"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  dev: 10.00
  test: 2.00
  lead: 4.00
  total: 24.00
assigned_lead: "Carlos Alvarado"
assigned_developer: "Backend / Frontend Squad +Despliegue"
last_updated: "2026-11-19"
---

# Historia de Usuario HU-MAS-059: Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-059` |
| **Título** | Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Combinatorias Contables |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Gestión Contable OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Administrador de Sistema |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-COMBINATORIA` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md`) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Estimación y Complejidad** | Media / **8.00 Story Points** (24.00 horas ideales) |
| **Estado** | `Generated` |

### 1.1. Propósito de Negocio
La administración del presupuesto de gasto corriente (**OPEX**) en Más Despliegue requiere la habilitación ágil de nuevas claves de imputación contable conforme se aperturan nuevos centros de costos o se reestructuran los servicios de soporte y mantenimiento en red móvil.

Esta historia de usuario implementa el componente interactivo (modal de diálogo y formulario reactivo) y los servicios transaccionales necesarios para que los analistas de GETEC den de alta unitaria una nueva combinatoria contable (`CECO`, `Cuenta Contable` y `Área Funcional`). El sistema audita la estructura sintáctica de los campos en el cliente y garantiza de forma atómica en el backend la no duplicidad de la terna contable frente al catálogo maestro, previniendo colisiones de claves y respondiendo con códigos de estado canónicos (HTTP 201 Created vs. HTTP 409 Conflict).

---

## 2. Contexto de Negocio y Criterios de Éxito

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX con privilegios de gestión presupuestal,
QUIERO:  Abrir una ventana modal interactiva para registrar una nueva combinatoria contable compuesta por Centro de Costos (CECO), Cuenta Contable y Área Funcional,
PARA:    Habilitar nuevas imputaciones de gasto operativo en el catálogo maestro, asegurando que la terna no exista previamente y evitando inconsistencias en la emisión de órdenes de compra en SAP ERP.
```

### 2.2. Criterios de Éxito
1. **Formulario Reactivo Asistido:** Modal emergente `mdlRegistroCombinatoria` con validación en caliente de obligatoriedad, tipografía y formatos:
   - `CECO`: Alfanumérico sin espacios (3 a 30 caracteres).
   - `Cuenta Contable`: Numérico estricto (6 a 10 dígitos).
   - `Área Funcional`: Alfanumérico normalizado a mayúsculas (2 a 30 caracteres).
2. **Control de Unicidad Atómica (`RN-MAS-022`):** Verificación previa en base de datos. Si la terna `(ceco, cuenta, area_funcional)` ya se encuentra registrada, el servicio rechaza la solicitud con HTTP 409 Conflict y emite el mensaje oficial `MSG-MAS-CMB-002`.
3. **Auditoría Inmutable (`RN-GLO-001`):** Inserción automática del usuario autenticado en sesión (`id_usuario_registro`), la marca temporal del servidor (`fecha_registro`) y el estado inicial `ACTIVO` (`estado = 1`).
4. **Seguridad y Control de Acceso (`RN-GLO-002`):** Restricción de ejecución al scope OAuth2 `mas_despliegue:presupuesto:combinatoria_opex:create`.
5. **Sincronización Reactiva UI:** Cierre automático del modal al confirmar la creación exitosa, emisión del toast `MSG-MAS-SUC-059` y refresco automático de la grilla principal (`HU-MAS-058`).

---

## 3. Especificación Funcional Nuclear

### 3.1. Reglas de Negocio Aplicables

| Código | Nombre de Regla | Definición y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La combinatoria contable representa una imputación pura de gasto operativo ante SAP FI/CO. Se exige de forma obligatoria la presencia de los tres atributos contables (`CECO`, `Cuenta`, `Área Funcional`). |
| **RN-MAS-022** | Validación Presupuestal OPEX y Clave Única de Combinatoria | El sistema audita la unicidad de la terna contable. Se prohíbe la inserción de registros cuya combinación de `ceco`, `cuenta` y `area_funcional` ya se encuentre activa en `combinatoria_opex`. La colisión emite `MSG-MAS-CMB-002`. |
| **RN-GLO-001** | Auditoría Inmutable | Todo nuevo registro persiste de forma automática e inalterable el identificador del usuario creador (`id_usuario_registro`), el timestamp del servidor (`fecha_registro`) y el estado inicial activo (`estado = 1`). |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con scope `mas_despliegue:presupuesto:combinatoria_opex:create`. |

### 3.2. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-059` | Éxito | *Combinatoria contable OPEX registrada exitosamente.* | Toast emitido tras la persistencia exitosa en base de datos. |
| `MSG-MAS-CMB-002` | Error | *La combinatoria contable ingresada ya existe.* | Alerta en modal cuando la terna (CECO, Cuenta, Área) colisiona con un registro existente (HTTP 409). |
| `MSG-MAS-ERR-059` | Error | *Debe completar todos los campos obligatorios con formatos contables válidos.* | Validación reactiva del formulario en caso de datos faltantes o inválidos. |
| `MSG-MAS-CNF-059` | Confirmación | *¿Está seguro de registrar la combinatoria contable CECO: {ceco}, Cuenta: {cuenta}, Área Funcional: {area_funcional}?* | Modal de confirmación previa si aplica. |

### 3.3. Comportamiento UI/UX y Matriz de Controles

```text
Modal: mdlRegistroCombinatoria (MatDialog)
Componentes Principales:
- frmRegistroCombinatoria: Formulario reactivo tipado.
- txtCeco: Cuadro de texto obligatorio (3 a 30 caracteres alfanuméricos).
- txtCuentaContable: Cuadro de texto obligatorio (numérico estricto, 6 a 10 dígitos).
- txtAreaFuncional: Cuadro de texto obligatorio (conversión automática a mayúsculas).
- btnGuardarCombinatoria: Botón principal de guardado; inactivo mientras el formulario sea inválido.
- btnCancelarRegistro: Botón de descarte que cierra el modal sin alterar datos.
- lblErrorDuplicidad: Alerta visible en caso de respuesta HTTP 409 (MSG-MAS-CMB-002).
- spnGuardandoCombinatoria: Spinner de bloqueo temporal mientras se ejecuta la petición HTTP POST.
```

### 3.4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Clic en '+ Nueva Combinatoria'"]) --> AbreModal["Abrir Modal mdlRegistroCombinatoria"]
    AbreModal --> FocoCeco["Foco automático en txtCeco"]
    
    FocoCeco --> IngresoDatos["Usuario completa CECO, Cuenta y Área Funcional"]
    IngresoDatos --> ValidaFormulario{"¿Formato y campos válidos?<br>(CECO alfanum, Cuenta 6-10 dig, Área alfanum)"}
    
    ValidaFormulario -- No --> MuestraErrorFront["Resaltar campos en rojo y deshabilitar botón Guardar"]
    MuestraErrorFront --> IngresoDatos
    
    ValidaFormulario -- Sí --> HabilitaGuardar["Habilitar btnGuardarCombinatoria"]
    HabilitaGuardar --> ClicGuardar["Clic en 'Guardar'"]
    
    ClicGuardar --> ActivaSpinner["Mostrar spnGuardandoCombinatoria y desactivar botón"]
    ActivaSpinner --> EnvioBackend["POST /presupuesto/combinatorias-opex (JSON)"]
    
    EnvioBackend --> ValidaUnicidad{"¿Terna contable existe en BD?<br>(ceco + cuenta + area_funcional)"}
    
    ValidaUnicidad -- Sí --> Retorna409["Backend responde HTTP 409 Conflict"]
    Retorna409 --> MuestraAlertaDuplicidad["Mostrar lblErrorDuplicidad: MSG-MAS-CMB-002<br>'La combinatoria contable ingresada ya existe'"]
    MuestraAlertaDuplicidad --> IngresoDatos

    ValidaUnicidad -- No --> Persistencia["INSERT en combinatoria_opex (estado=1, usuario, fecha)"]
    Persistencia --> Retorna201["Backend responde HTTP 201 Created"]
    Retorna201 --> CierraModal["Cerrar Diálogo Modal"]
    CierraModal --> MuestraToast["Emitir Toast MSG-MAS-SUC-059"]
    MuestraToast --> RefrescaGrilla["Recargar Grilla tblCombinatoriasOpex (HU-MAS-058)"]
    RefrescaGrilla --> FinExito(["🟢 Fin: Combinatoria Habilitada en Catálogo"])
```

### 3.5. Criterios de Aceptación BDD (Cucumber / Gherkin)

```gherkin
@HU-MAS-059 @smoke @happy_path
Escenario: Registro exitoso de una nueva combinatoria contable OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:create" está autenticado
  Y abrió el modal "mdlRegistroCombinatoria"
  Cuando ingresa el CECO "PEN100100", la Cuenta "601101" y el Área Funcional "F001"
  Y presiona el botón "btnGuardarCombinatoria"
  Entonces el sistema valida que la terna contable no existe en la base de datos
  Y persiste el nuevo registro en "combinatoria_opex" con estado ACTIVO
  Y cierra el modal de registro
  Y despliega el mensaje de éxito oficial "MSG-MAS-SUC-059"
  Y actualiza la grilla de combinatorias mostrando el nuevo registro

@HU-MAS-059 @negative @business_rule
Escenario: Bloqueo de registro por clave contable duplicada
  Dado que en el catálogo ya existe una combinatoria con CECO "PEN100100", Cuenta "601101" y Área Funcional "F001"
  Cuando el usuario intenta guardar exactamente la misma terna en el formulario
  Entonces el backend responde con código HTTP 409 Conflict
  Y el modal resalta la alerta "lblErrorDuplicidad" con el mensaje oficial "MSG-MAS-CMB-002": "La combinatoria contable ingresada ya existe."
  Y mantiene el modal abierto permitiendo al usuario corregir los valores

@HU-MAS-059 @negative @validation
Escenario: Bloqueo de envío por campos requeridos incompletos o formato inválido
  Dado que el usuario ingresa un CECO pero deja la Cuenta Contable en blanco o ingresa texto en lugar de números
  Cuando observa el estado del formulario
  Entonces el botón "btnGuardarCombinatoria" se mantiene inactivo
  Y los campos afectados se resaltan en rojo con los mensajes de validación correspondientes

@HU-MAS-059 @alternative @cancel
Escenario: Cancelación del registro y preservación de estado
  Dado que el usuario completó parcialmente los campos en el modal de registro
  Cuando hace clic en "btnCancelarRegistro" o presiona la tecla Escape
  Entonces el modal se cierra sin enviar datos al backend
  Y no se realiza ninguna modificación en la tabla "combinatoria_opex"
```

---

## 4. Especificación Técnica Nuclear

### 4.1. Contrato de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Registro de Combinatorias Contables OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoint para el alta unitaria interactiva de combinatorias contables OPEX con validación de unicidad.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway AWS
paths:
  /presupuesto/combinatorias-opex:
    post:
      tags:
        - Combinatorias Contables OPEX
      summary: Crear una nueva combinatoria contable OPEX
      operationId: crearCombinatoriaOpex
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:combinatoria_opex:create
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CrearCombinatoriaOpexDTO'
      responses:
        '201':
          description: Combinatoria creada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CombinatoriaOpexDTO'
        '400':
          description: Datos de entrada inválidos o incompletos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'
        '409':
          description: Conflicto de unicidad - La combinatoria contable ya existe
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorRespuestaDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:combinatoria_opex:create: Creación de combinatorias contables OPEX

  schemas:
    CrearCombinatoriaOpexDTO:
      type: object
      required:
        - ceco
        - cuenta
        - areaFuncional
      properties:
        ceco:
          type: string
          pattern: '^[A-Za-z0-9_-]{3,30}$'
          example: "PEN100100"
          description: Código del Centro de Costos
        cuenta:
          type: string
          pattern: '^[0-9]{6,10}$'
          example: "601101"
          description: Código numérico de Cuenta Contable
        areaFuncional:
          type: string
          pattern: '^[A-Za-z0-9_-]{2,30}$'
          example: "F001"
          description: Código de Área Funcional (se normaliza en mayúsculas)

    CombinatoriaOpexDTO:
      type: object
      properties:
        idCombinatoria:
          type: integer
          format: int64
          example: 1046
        ceco:
          type: string
          example: "PEN100100"
        cuenta:
          type: string
          example: "601101"
        areaFuncional:
          type: string
          example: "F001"
        estado:
          type: integer
          example: 1
        usuarioRegistro:
          type: string
          example: "calvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-11-11T16:30:00Z"

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-CMB-002"
        mensaje:
          type: string
          example: "La combinatoria contable ingresada ya existe."

  responses:
    NoAutorizado:
      description: Token JWT expirado o no enviado
    Prohibido:
      description: El token no posee el scope requerido
```

### 4.2. Modelos de Dominio y DTOs (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public final class CrearCombinatoriaDTOs {

    private CrearCombinatoriaDTOs() {}

    public record CrearCombinatoriaRequest(
        @NotBlank(message = "El Centro de Costos (CECO) es obligatorio")
        @Size(min = 3, max = 30, message = "El CECO debe tener entre 3 y 30 caracteres")
        @Pattern(regexp = "^[A-Za-z0-9_-]+$", message = "El CECO contiene caracteres no permitidos")
        String ceco,

        @NotBlank(message = "La Cuenta Contable es obligatoria")
        @Pattern(regexp = "^[0-9]{6,10}$", message = "La Cuenta Contable debe ser numérica de 6 a 10 dígitos")
        String cuenta,

        @NotBlank(message = "El Área Funcional es obligatoria")
        @Size(min = 2, max = 30, message = "El Área Funcional debe tener entre 2 y 30 caracteres")
        @Pattern(regexp = "^[A-Za-z0-9_-]+$", message = "El Área Funcional contiene caracteres no permitidos")
        String areaFuncional
    ) {
        public CrearCombinatoriaRequest {
            ceco = ceco != null ? ceco.trim().toUpperCase() : null;
            cuenta = cuenta != null ? cuenta.trim() : null;
            areaFuncional = areaFuncional != null ? areaFuncional.trim().toUpperCase() : null;
        }
    }
}
```

### 4.3. Lógica de Servicio y Control de Unicidad
```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.common.exception.DuplicateResourceException;
import com.telefonica.masdespliegue.presupuesto.dto.CombinatoriaOpexDTOs.CombinatoriaOpexResponse;
import com.telefonica.masdespliegue.presupuesto.dto.CrearCombinatoriaDTOs.CrearCombinatoriaRequest;
import com.telefonica.masdespliegue.presupuesto.entity.CombinatoriaOpex;
import com.telefonica.masdespliegue.presupuesto.repository.CombinatoriaOpexRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class RegistroCombinatoriaOpexService {

    private final CombinatoriaOpexRepository repository;

    @Transactional
    public CombinatoriaOpexResponse registrarCombinatoria(CrearCombinatoriaRequest request) {
        String ceco = request.ceco();
        String cuenta = request.cuenta();
        String areaFuncional = request.areaFuncional();

        // Validación de Unicidad RN-MAS-022
        boolean existe = repository.existsByCecoAndCuentaAndAreaFuncional(ceco, cuenta, areaFuncional);
        if (existe) {
            log.warn("Intento de registro de combinatoria duplicada: CECO={}, Cuenta={}, AF={}", ceco, cuenta, areaFuncional);
            throw new DuplicateResourceException("MSG-MAS-CMB-002", "La combinatoria contable ingresada ya existe.");
        }

        String usuario = SecurityContextHolder.getContext().getAuthentication().getName();

        CombinatoriaOpex nueva = new CombinatoriaOpex();
        nueva.setCeco(ceco);
        nueva.setCuenta(cuenta);
        nueva.setAreaFuncional(areaFuncional);
        nueva.setEstado(1);
        nueva.setUsuarioRegistro(usuario);

        CombinatoriaOpex guardada = repository.save(nueva);

        log.info("Combinatoria OPEX registrada exitosamente. ID: {}, Usuario: {}", guardada.getIdCombinatoria(), usuario);

        return new CombinatoriaOpexResponse(
            guardada.getIdCombinatoria(),
            guardada.getCeco(),
            guardada.getCuenta(),
            guardada.getAreaFuncional(),
            guardada.getEstado(),
            guardada.getUsuarioRegistro(),
            guardada.getFechaRegistro()
        );
    }
}
```

### 4.4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as "Analista GETEC / Supervisor Finanzas"
    participant Front as "FrontEnd Angular 18+ (MatDialog)"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Usuario ->> Front: Completa CECO, Cuenta y Área Funcional y pulsa 'Guardar'
    Front ->> Gateway: POST /presupuesto/combinatorias-opex (JSON)
    Gateway ->> MS: Valida Scope 'mas_despliegue:presupuesto:combinatoria_opex:create'
    MS ->> Aurora: SELECT EXISTS (SELECT 1 FROM combinatoria_opex WHERE ceco=:ceco AND cuenta=:cuenta AND area_funcional=:af)
    Aurora -->> MS: False (No existe)
    MS ->> Aurora: INSERT INTO combinatoria_opex (ceco, cuenta, area_funcional, estado, id_usuario_registro, fecha_registro)
    Aurora -->> MS: ID generado (1046)
    MS -->> Gateway: 201 Created (CombinatoriaOpexDTO)
    Gateway -->> Front: 201 Created
    Front ->> Front: Cierra modal mdlRegistroCombinatoria
    Front -->> Usuario: Emite toast de éxito MSG-MAS-SUC-059
    Front ->> Gateway: Dispara recarga de grilla GET /presupuesto/combinatorias-opex
```

---

## 5. Matriz de Trazabilidad y Validación (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-059-01** | Registro exitoso de combinatoria inexistente | RN-MAS-010, RN-MAS-022 | Retorna HTTP 201 Created con entidad persistida en estado ACTIVO | Crítica |
| **TC-MAS-059-02** | Intento de registro con terna duplicada | RN-MAS-022 | Retorna HTTP 409 Conflict con mensaje `MSG-MAS-CMB-002` | Crítica |
| **TC-MAS-059-03** | Envío con Cuenta Contable no numérica o corta | Validación | Error de validación HTTP 400 Bad Request | Alta |
| **TC-MAS-059-04** | Normalización de mayúsculas en CECO y Área Funcional | Integridad | Persistencia en BD en mayúsculas sin espacios en blanco | Media |
| **TC-MAS-059-05** | Trazabilidad inmutable de usuario autenticado | RN-GLO-001 | El campo `usuario_registro` toma automáticamente el username del JWT | Alta |
| **TC-MAS-059-06** | Intento de creación sin scope `create` | RN-GLO-002 | Retorna HTTP 403 Forbidden | Crítica |
| **TC-MAS-059-07** | Cancelación del formulario interactivo | UI/UX | Cierre de modal sin llamadas de inserción a base de datos | Menor |

