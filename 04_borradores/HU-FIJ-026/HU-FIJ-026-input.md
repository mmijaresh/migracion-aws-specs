---
id: HU-FIJ-026
title: Bandeja y Circuito de Firma Digital Pendiente de Acta OPEX en Red Fija
epic: HL-133
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_PORCENTAJE_OC"
bounded_context: fija
antecessor_stories:
  - HU-FIJ-001
  - HU-FIJ-020
  - HU-FIJ-024
successor_stories:
  - HU-FIJ-027
participants_raci:
  - Rol A: Gerente de Operaciones / Infraestructura
  - Rol R: Supervisor de Obra, Jefe EECC, Jefe TDP
  - Rol C: Gestores de Certificación Integratel
  - Rol I: Auditoría Externa y Control Presupuestal
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
  - RN-FIJ-049
  - RN-FIJ-050
status: Draft
priority: High
---

# Borrador Funcional: Bandeja y Circuito de Firma Digital Pendiente de Acta OPEX en Red Fija

---

## 1. Identificación y Requerimiento de Negocio

### 1.1 Historia de Usuario
**Como** Supervisor de Obra, Jefe de Empresa Colaboradora (EECC), Jefe TDP o Gerente de Operaciones de Red Fija,  
**Quiero** acceder a la Bandeja de Firma Digital Pendiente de Acta OPEX, filtrar las solicitudes por ámbito operativo (`fija`), revisar la galería y comprimir paquetes ZIP de evidencias de campo, y ejecutar la aprobación individual o masiva por rol de la **Solicitud de Orden de Compra (OC) de tipo Certificación (`codigo_solicitud`)** asociada al Itemplan (o registrar su rechazo motivado),  
**Para** garantizar la validez legal y financiera de la certificación de gastos operativos (OPEX), autorizando el pase desatendido a pre-certificación (estado `22`) y habilitación en la bandeja de Solicitudes OC (`GTEC`) del ERP corporativo.


### 1.2 Módulo Funcional y Origen
* **Sistema Target:** `Plan Obra 2.0` / `HubLean`
* **Módulo:** Mantenimiento y Certificación de Obras $\rightarrow$ Firma Digital $\rightarrow$ Firma Digital OPEX
* **Nivel de Complejidad:** Alta (Flujo multinivel jerárquico, firmas independientes, firmas masivas y empaquetado híbrido de evidencias en nube/local).

---

## 2. Contexto Operativo y Flujo de Proceso Vinculado

### 2.1 Flujo de Proceso Relacionado
Esta historia deriva y forma parte ejecutiva del flujo oficial:
* **Flujo de Proceso:** `02_contexto/flujos/fija/firma_digital_pdt_acta.md` (`FLUJO-FIJ-FIRMA-DIGITAL-PDT-ACTA`)
* **Posición RACI:** 
  - **Supervisor / Jefe EECC / Jefe TDP:** Rol **R** (Ejecutores de validación y firma por nivel).
  - **Gerente:** Rol **A** (Aprobador final del circuito de firma digital).
  - **Sistema HubLean:** Rol **R** (Orquestador desatendido de transiciones, reglas y resguardo en almacenamiento de evidencias).

### 2.2 Secuencia de Navegación Operativa
1. **Paso Previo:** El usuario accede al menú lateral de HubLean `Firma Digital` y selecciona la opción `Firma Digital OPEX`.
2. **Filtrado de Ámbito:** En el panel de acciones desplegable (esquina inferior derecha), selecciona el botón de filtrado y elige el dominio `Fija` (Red Fija).
3. **Carga de Tabla:** El sistema despliega la grilla de solicitudes pendientes filtradas según el rol del usuario, subproyectos habilitados y EECC asignada.
4. **Auditoría de Evidencias (Opcional):** El usuario inspecciona la galería fotográfica de la obra en el visor emergente o solicita la generación del paquete comprimido ZIP.
5. **Firma o Rechazo:** 
   - **Firma Individual / Masiva:** El usuario valida las solicitudes. Si cumple con los niveles requeridos (Supervisor + TDP + EECC), el Gerente concede la firma final.
   - **Rechazo Motivado:** El usuario presiona la opción de cancelación, especifica obligatoriamente el motivo de devolución y el sistema revierte la solicitud al estado `PRE-LIQUIDADO`.
6. **Paso Posterior:** Al completarse la firma del Gerente, la obra pasa automáticamente a estado `PRE-CERTIFICADO` (Pendiente OC) y se habilita en la bandeja de gestión de solicitudes OC (`GTEC`).

---

## 3. Comportamiento de Pantalla y Matriz de Controles UI

| ID Control | Nombre del Control | Tipo de Control | Obligatorio | Comportamiento Reactivo / Regla UI | Estado Auditoría |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `ctrl_menu_opcion` | Opción 'Firma Digital OPEX' | Menú Navegación | Sí | Despliega la interfaz principal de validación de actas OPEX. | `✅ [Dato Entregado]` |
| `ctrl_btn_acciones` | Menú Flotante de Acciones | Botón Flotante | Sí | Ubicado en esquina inferior derecha. Al hacer clic, despliega menú de filtrado. | `✅ [Dato Entregado]` |
| `ctrl_drop_sistema` | Selector Ámbito/Sistema | Desplegable (Dropdown) | Sí | Opciones: `Fija` / `Más Despliegue`. Al elegir `Fija`, consulta la base de Red Fija. | `✅ [Dato Entregado]` |
| `ctrl_filtro_subp` | Filtro Subproyecto / Zonal | Combo Búsqueda | No | Permite acotar la grilla a un subproyecto, zonal o EECC específico. | `✅ [Dato Entregado]` |
| `ctrl_filtro_prio` | Filtro EECC Prioritaria | Checkbox / Toggle | No | Al activarse (ej. EECC Lari), filtra exclusivamente las firmas prioritarias. | `✅ [Dato Entregado]` |
| `ctrl_grid_pdt` | Grilla Solicitudes Pendientes | Tabla DataTables | Sí | Muestra filas con datos: Itemplan, Solicitud, Proyecto, Subproyecto, EECC, Zonal, OC, Costo Total, Estado Firma, PEP1, PEP2. | `✅ [Dato Entregado]` |
| `ctrl_btn_firmar` | Icono Validar Firma | Botón Acción Fila | No | Visible solo si el rol del usuario tiene habilitado firmar en la etapa actual. | `✅ [Dato Entregado]` |
| `ctrl_btn_rechazar` | Icono Cancelar Firma | Botón Acción Fila | No | Despliega ventana modal para ingresar el comentario/motivo de rechazo obligatorio. | `✅ [Dato Entregado]` |
| `ctrl_modal_motivo` | Comentario de Rechazo | TextArea Modal | Sí (en rechazo) | Campo obligatorio. Si está vacío, bloquea el botón de confirmación de rechazo. | `✅ [Dato Entregado]` |
| `ctrl_btn_fotos` | Icono Ver Evidencias | Botón Acción Fila | No | Abre ventana modal interactiva con la galería fotográfica almacenada en local/nube. | `✅ [Dato Entregado]` |
| `ctrl_btn_zip` | Icono Descargar ZIP | Botón Acción Fila | No | Empaqueta en segundo plano los archivos de fotos, expedientes, diseño y cotización. | `✅ [Dato Entregado]` |
| `ctrl_btn_masivo` | Botón Firma Masiva | Botón Cabecera | No | Habilita la aprobación en lote de todas las solicitudes visibles en la grilla. | `✅ [Dato Entregado]` |

---

## 4. Reglas de Negocio Aplicables

* **`RN-GLO-002` (Auditoría Inmutable de Sesión):** Registro inmutable de la identidad del usuario, fecha/hora y canal transaccional en toda aprobación o rechazo.
* **`RN-GLO-005` (Seguridad de Acceso RBAC):** Restricción estricta de visibilidad de ítems según los ámbitos y permisos otorgados al token JWT.
* **`RN-FIJ-020` (Circuito Jerárquico de Firmas Digitales):** ORDEN SECUENCIAL: Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente. El Gerente no puede firmar sin las firmas previas del Jefe TDP y la firma independiente del Jefe EECC (salvo excepción por subproyecto).
* **`RN-FIJ-024` (Condicionamiento de Firma EECC):** Si el subproyecto tiene configurada la firma EECC como `Deshabilitada`, se omite el requisito de la contrata y el Gerente puede aprobar con la sola validación de la línea interna TDP.
* **`RN-FIJ-049` (Prerrequisitos y Condicionalidad de Firma Final Gerente):** Validación de firmas del Jefe TDP y Jefe EECC previo a conmutar al estado `22` (PRE-CERTIFICADO).
* **`RN-FIJ-050` (Protocolo de Rechazo Motivado de Firma Digital):** Comentario obligatorio en rechazo, estado de firma `Cancelado` (`idEstadoFirma = 6`) y devolución del Itemplan a `PRE-LIQUIDADO`.


---

## 5. Mensajería del Sistema

* **`MSG-FIJ-020A` (Éxito de Firma Individual):** `"La firma digital para la solicitud [CODIGO_SOLICITUD] del Itemplan [ITEMPLAN] se registró correctamente."`
* **`MSG-FIJ-020B` (Éxito de Firma Masiva):** `"Se procesaron y firmaron exitosamente [CANTIDAD] solicitudes de firma OPEX."`
* **`MSG-FIJ-020C` (Error de Precondición por Roles):** `"No se puede completar la firma del Gerente: La solicitud requiere la firma previa del Jefe TDP y/o Jefe EECC."`
* **`MSG-FIJ-036A` (Rechazo Conforme):** `"La solicitud [CODIGO_SOLICITUD] ha sido rechazada exitosamente. El Itemplan retornó a estado Pre-Liquidado."`
* **`MSG-FIJ-036B` (Error de Comentario Vacío):** `"Debe ingresar obligatoriamente un motivo de rechazo para cancelar la firma digital."`
* **`MSG-FIJ-EV01` (Error de Evidencia):** `"No se encontraron archivos de evidencia ni en el servidor local ni en el almacenamiento en la nube Huawei Cloud OBS."`

---

## 6. Referencias Visuales y Auditoría de Brechas

### 6.1 Referencias Visuales
* **Captura de Menú y Selección OPEX:** `assets/menu_firma_digital_opex.png` (Ubicación en el árbol de navegación de HubLean: Firma Digital $\rightarrow$ Firma Digital OPEX).

```markdown
![Navegación Firma Digital OPEX](assets/menu_firma_digital_opex.png)
```

### 6.2 Auditoría de Brechas y Declaraciones de Completitud
* `✅ [Dato Entregado]`: Menú de navegación, filtrado por ámbito (`fija`), selección de sistema, grilla DataTables, firmas individuales y masivas.
* `✅ [Dato Entregado]`: Jerarquía de roles (Supervisor, EECC, Jefe TDP, Gerente) y regla de firma independiente de la contrata.
* `✅ [Dato Entregado]`: Flujo de evidencias con visor fotográfico y empaquetado ZIP con resiliencia híbrida (Local / Huawei Cloud OBS).
* `⚠️ [POR DEFINIR / TARGET AWS]`: Definición del broker de eventos Kafka MSK para notificar la aprobación de la firma digital OPEX en tiempo real al microservicio de certificación en Spring Boot 3.

---

## 7. Criterios de Aceptación Funcionales BDD (Sintaxis Gherkin)

### `@smoke` `@happy_path`
```gherkin
Característica: Carga y Filtrado de Bandeja de Firma Digital OPEX Red Fija
  Como Supervisor de Obra de Red Fija
  Quiero filtrar la bandeja de firma digital OPEX seleccionando el sistema Fija
  Para visualizar los Itemplans pendientes correspondientes a mi jurisdicción

  Escenario: Filtrado exitoso de solicitudes OPEX para Red Fija
    Dado que el usuario autenticado tiene el rol "Supervisor de Obra"
    Y se encuentra en la ruta "/FirmaDigital/FirmaDigitalOpex"
    Cuando abre el panel flotante de acciones y selecciona el ámbito "Fija"
    Y presiona el botón "Aceptar"
    Entonces el sistema debe consultar la bandeja de solicitudes OPEX de Red Fija
    Y debe desplegar la grilla con las columnas "Itemplan", "Solicitud", "Proyecto", "Subproyecto", "EECC", "Zonal", "Orden Compra", "Costo Total" y "Estado Firma"
```

### `@happy_path` `@validation`
```gherkin
Característica: Firma Digital Jerárquica OPEX por Rol Gerente
  Como Gerente de Operaciones
  Quiero firmar digitalmente una solicitud OPEX que cuenta con firmas previas de TDP y EECC
  Para autorizar el pase a pre-certificación de la obra

  Escenario: Aprobación exitosa de firma digital por Gerente
    Dado que la solicitud "SOL-OPEX-2026-001" del Itemplan "FO-2026-1002" cuenta con la firma aprobada del Jefe TDP
    Y cuenta con la firma aprobada de la Empresa Colaboradora "LARI"
    Cuando el usuario con rol "Gerente" presiona el icono de validar en la fila correspondiente
    Entonces el sistema registra el movimiento de trazabilidad con acción "Validacion Firma Digital" y bitácora "Aprobacion Opex"
    Y actualiza el estado de la firma digital a "Aprobado Gerente"
    Y transiciona automáticamente el estado del Itemplan a "22" (PRE-CERTIFICADO)
    Y muestra el mensaje de éxito "MSG-FIJ-020A"
```

### `@negative` `@validation`
```gherkin
Característica: Bloqueo de Firma Gerente por Falta de Prerrequisitos
  Como Gerente de Operaciones
  Quiero que el sistema impida firmar si falta la aprobación del Jefe TDP o de la EECC
  Para prevenir certificaciones indebidas de gastos OPEX

  Escenario: Intento de firma por Gerente sin aprobación previa de Jefe TDP
    Dado que la solicitud "SOL-OPEX-2026-005" del Itemplan "FO-2026-1005" se encuentra en estado "Pendiente Firma TDP"
    Cuando el usuario con rol "Gerente" intenta presionar la opción de validar firma
    Entonces el sistema debe rechazar la transacción
    Y debe mostrar el aviso de bloqueo "MSG-FIJ-020C" ("No se puede completar la firma del Gerente: La solicitud requiere la firma previa del Jefe TDP y/o Jefe EECC.")
    Y la solicitud debe permanecer en su estado actual sin alterar el estado del Itemplan
```

### `@negative` `@validation`
```gherkin
Característica: Rechazo Motivado de Firma Digital OPEX
  Como Jefe TDP
  Quiero rechazar una firma digital OPEX ingresando el comentario de sustento
  Para devolver el Itemplan al estado Pre-Liquidado por observaciones técnicas

  Escenario: Rechazo de firma con motivo obligatorio completado
    Dado que el usuario con rol "Jefe TDP" visualiza la solicitud "SOL-OPEX-2026-010"
    Cuando presiona el icono "Cancelar Firma"
    Y en la ventana modal emergente ingresa el motivo "Fotos de empalme ilegibles en expediente"
    Y presiona "Confirmar Rechazo"
    Entonces el sistema registra el evento con estado de firma "Cancelado" y bitácora "Rechazo Opex"
    Y revierte el estado del Itemplan a "PRE-LIQUIDADO"
    Y muestra el mensaje de confirmación "MSG-FIJ-036A"
```
