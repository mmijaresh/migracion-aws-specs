---
id: HU-SIT-008
title: "Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios"
epic: "Operaciones Masivas y Actualización en Lote de Códigos Únicos"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-049
  - RN-SIT-050
  - RN-SIT-051
  - RN-SIT-052
  - RN-SIT-053
  - RN-SIT-054
  - RN-SIT-055
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-10-06
---

# HU-SIT-008 -- Entregable Unificado: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

> **Tipo de Documento:** Entregable Unificado Docs-as-Code (5 Secciones Canónicas)  
> **Audiencia:** Product Owners, Comités de Arquitectura, Líderes Técnicos, Gestores de Arrendamientos y Analistas QA  
> **Dominio:** `sites_inventory` | **Bounded Context:** `gestion_codigos_unicos`  
> **Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS)  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Contratos, Operaciones, Administrador) autorizados para la gestión masiva de condiciones de arrendamiento, términos contractuales y régimen de propiedad según matriz RBAC. Resto de secciones preservadas íntegramente.

---

## 1. Resumen Ejecutivo y Declaración de la Historia

### 1.1 Declaración de la Historia
**Como** Usuario autenticado con rol `Contratos`, `Operaciones` o `Administrador` autorizado para la gestión masiva de condiciones de arrendamiento, términos contractuales y régimen de propiedad,  
**Quiero** Importar en lote plantillas tabulares (Excel `.xlsx` o `.csv`) para actualizar de forma masiva los acuerdos de arrendamiento, cánones de renta, plazos contractuales, razones sociales de propietarios, régimen de tenencia física y condiciones de ocupación en vía pública de múltiples códigos únicos,  
**Para** Mantener al día la información económica, legal e inmobiliaria de las estaciones celulares, asegurar la correcta imputación de costos de renta, evitar contingencias contractuales por vencimiento inadvertido de plazos forzosos o preavisos de rescisión, y garantizar la trazabilidad inmutable de los convenios inmobiliarios en todo el inventario activo.

### 1.2 Justificación de Negocio y Beneficio
La permanencia física de las estaciones celulares depende de acuerdos de arrendamiento con propietarios privados, operadores coubicados, empresas torreras corporativas y entidades públicas. `HU-SIT-008` formaliza las 10 opciones contractuales e inmobiliarias del motor masivo (`HU-SIT-005`):
1. **Regímenes diferenciados por elemento físico:** Infraestructura (torre), suelo (piso/predio raíz), subarrendamientos, espacios adicionales para equipamiento complementario y servidumbres de paso.
2. **Diferenciación económica estricta:** Modalidades onerosas con renta (donde se valida monto $> 0$ y moneda PEN/USD) y modalidades no onerosas o cedidas sin renta (donde se bloquea la exigencia de canon).
3. **Gobierno de plazos y términos legales:** Control de vigencias (inicio $\ge 1990$, fin $>$ inicio), plazos forzosos con/sin penalidad, días de preaviso y afectación bajo dominio de vía pública municipal.
4. **Segregación estricta RBAC:** Denegación reactiva en selector del Paso 1 que solo expone a `Contratos` los términos globales de disolución y vía pública, y a `Operaciones` la tenencia física y propietarios con/sin renta.

---

## 2. Especificación Funcional Resumida

### 2.1 Matriz de Casuísticas y Control RBAC (`RN-SIT-055`, `RN-SIT-005`)
El selector "¿Qué vas a actualizar?" aplica denegación silenciosa en frontend mediante filtrado reactivo de opciones según los roles del token JWT:

| Casuística / Opción en Selector | Rol RBAC Requerido | Columnas Clave / Obligatorias | Reglas Asociadas |
| :--- | :--- | :--- | :---: |
| **1. Propietario de infraestructura con renta** | `Operaciones` | `Código Único`, `Tipo de Adquisición`, `Razón Social`, `Clasificación del Tercero`, `Monto de Renta` ($> 0$), `Tipo de Moneda` (PEN/USD), `Fecha de Inicio`, `Fecha de Fin` ($> \text{Inicio}$), `Tipo de Plazo` | `RN-SIT-049`, `050`, `052`, `053` |
| **2. Propietario de infraestructura sin renta** | `Operaciones` | `Código Único`, `Tipo de Adquisición`, `Razón Social / Titular`, `Tipo de Plazo` (sin campos de monto/moneda) | `RN-SIT-050`, `052`, `053` |
| **3. Propietario de piso con renta** | `Operaciones` | `Código Único`, `Tipo de Adquisición`, `Razón Social`, `Clasificación`, `Monto de Renta`, `Tipo de Moneda`, `Fecha Inicio`, `Fecha Fin`, `Tipo de Plazo` | `RN-SIT-049`, `050`, `052` |
| **4. Propietario de piso sin renta** | `Operaciones` | `Código Único`, `Tipo de Adquisición`, `Razón Social / Titular` (no exige canon) | `RN-SIT-050`, `052` |
| **5. Propietario de piso subarrendamiento con renta**| `Operaciones` | `Código Único`, `Razón Social Subarrendador`, `Monto de Renta`, `Tipo de Moneda`, `Fecha Inicio`, `Fecha Fin` | `RN-SIT-049`, `050`, `052` |
| **6. Propietario de piso subarrendamiento sin renta**| `Operaciones` | `Código Único`, `Razón Social Subarrendador` (gratuito o comodato) | `RN-SIT-050`, `052` |
| **7. Propietario de espacio adicional con renta** | `Operaciones` | `Código Único`, `Razón Social`, `Monto de Renta`, `Tipo de Moneda`, `Fecha Inicio`, `Fecha Fin` | `RN-SIT-049`, `050`, `052` |
| **8. Propietario de espacio adicional sin renta** | `Operaciones` | `Código Único`, `Razón Social Titular` (espacio cedido sin costo) | `RN-SIT-050`, `052` |
| **9. Propietario de servidumbre de paso** | `Operaciones` | `Código Único`, `Tipo de Adquisición`, `Razón Social Titular de Paso`, `Condición de Renta` (`Con Renta`/`Sin Renta`), `Monto` y `Moneda` (condicionales) | `RN-SIT-050`, `052` |
| **10. Términos contractuales, disolución e instalación en vía pública** | `Contratos` | `Código Único`, `Fecha de Fin de Contrato`, `Disolución Contractual`, `Indicativo de Renta Global`, `Tipo de Adquisición`, `Razón Social`, `Clasificación`, `Instalación en Vía Pública` (`Sí`/`No`) | `RN-SIT-049`, `050`, `052`, `053`, `054` |

### 2.2 Reglas de Negocio Centrales
* **`RN-SIT-049` (Integridad Cronológica y Vigencia):** Fechas en formato `DD/MM/YYYY`, $\ge 01/01/1990$ (`MSG-SIT-ERR-045`), y Fecha Fin estrictamente posterior a Fecha Inicio (`MSG-SIT-ERR-044`).
* **`RN-SIT-050` (Coherencia Económica en Modalidades con Renta):** Si es "Con Renta", Monto $> 0.00$ decimal obligatorio (`MSG-SIT-ERR-042`) y Moneda en catálogo (`PEN` / `USD`, `MSG-SIT-ERR-043`). En "Sin Renta", se prohíbe/inhabilita exigencia económica.
* **`RN-SIT-051` (Consistencia Numérica de Plazos y Preaviso):** Plazo en Años $\ge 0$ entero y Preaviso en Días $\ge 0$ entero.
* **`RN-SIT-052` (Catálogos Homologados de Arrendadores y Terceros):** Razón social debe coincidir exactamente con el catálogo maestro corporativo (`MSG-SIT-ERR-046`). Clasificación de Tercero en catálogo oficial (`MSG-SIT-ERR-048`).
* **`RN-SIT-053` (Coherencia de Disolución Contractual):** Tipo de plazo forzoso en catálogo (`MSG-SIT-ERR-047`). Si `Tipo de Adquisición = Propio`, no se admiten términos de penalidad por rescisión a terceros.
* **`RN-SIT-054` (Restricción Inmobiliaria por Vía Pública):** Si `Instalación en Vía Pública = 'Sí'`, el régimen de piso es de dominio público y no admite canon privado a terceros.
* **`RN-SIT-035` / `RN-SIT-036` (Tolerancia a Fallos y Auditoría Atómica):** En Paso 3 solo se persisten registros con estado `OK`. Bitácora histórica obligatoria con origen `"IMPORTACIÓN MASIVA"`. Falla de log produce rollback atómico (`MSG-SIT-ERR-013`).

---

## 3. Especificación Técnica Resumida

### 3.1 Arquitectura de Componentes
* **Frontend:** Angular 17+ Standalone Components, Reactive Forms, PrimeNG Dropdown y FileUpload, NgRx Store con inyección de JWT claims para filtrado reactivo del selector.
* **Backend:** Microservicio `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Spring Data JPA / Hibernate Validator / Jackson CSV & POI Streaming).
* **Persistencia:** Amazon Aurora PostgreSQL 16 Multi-AZ. Entidades involucradas: `sitio`, `sitio_contrato`, `sitio_propietario`, `sitio_subarrendamiento`, `sitio_servidumbre_paso` y `historico_codigo_unico`.

### 3.2 Contratos de Endpoints REST
* `POST /api/v1/sitios/importacion-masiva/contratos/validar`: Recibe archivo multipart, código de entidad/casuística y mapeo de columnas. Valida sintáctica y semánticamente el lote. Retorna `sessionImportId`, resumen de conformes/errores y grilla de validación con mensajes del catálogo oficial.
* `POST /api/v1/sitios/importacion-masiva/contratos/ejecutar`: Recibe `sessionImportId`. Persiste en chunks transaccionales de 100 registros únicamente las filas `OK`. Inserta bitácora de auditoría inmutable (`historico_codigo_unico`). Retorna total de actualizados (`MSG-SIT-SUC-003`).
* `GET /api/v1/sitios/importacion-masiva/plantillas/{entidad}`: Descarga plantilla base Excel/CSV preformateada.
* `GET /api/v1/sitios/importacion-masiva/catalogos/{entidad}`: Descarga archivo Excel con los maestros de razones sociales, monedas, clasificaciones y tipos de plazo.

### 3.3 Event Streaming Asíncrono (Kafka)
* **Tópico:** `telecom.sites.contratos.eventos.v1`
* **Evento:** `ImportacionMasivaContratosCompletadaEvent` con identificadores de sitios, tipo de actualización, usuario y timestamp para sincronización con SAP/ERP Inmobiliario y módulo de Finanzas/Cuentas por Pagar.

---

## 4. Criterios de Aceptación BDD (Gherkin)

```gherkin
Feature: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

  Background:
    Given un usuario autenticado en la plataforma Sites Inventory
    And se ubica en el módulo "/uniquecodes/import-masive" en el Paso 1 ("Importar archivo")

  @HU-SIT-008 @smoke @happy_path
  Scenario: Actualización masiva exitosa de propietarios de infraestructura con renta
    Given el usuario posee el Rol "Operaciones"
    When despliega el selector "¿Qué vas a actualizar?" y selecciona "Propietario de infraestructura con renta"
    And carga un archivo ".xlsx" con 30 sitios con razones sociales homologadas, montos positivos y monedas válidas
    And presiona "CONTINUAR" y luego "VERIFICAR Y VALIDAR" en el Paso 2
    Then el sistema valida la existencia en inventario activo (RN-SIT-032)
    And valida coherencia económica con montos mayores a cero y monedas PEN/USD (RN-SIT-050)
    And valida que la fecha de fin sea estrictamente mayor a la fecha de inicio (RN-SIT-049)
    And la grilla muestra los 30 registros con badge "OK"
    When el usuario pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN" en el Paso 3 y acepta el modal MSG-SIT-CNF-002
    Then los 30 sitios persisten sus datos contractuales en base de datos
    And cada sitio registra su traza en la bitácora histórica bajo el canal "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se notifica el toast de éxito MSG-SIT-SUC-003

  @HU-SIT-008 @rbac @denegacion_silenciosa
  Scenario: Filtrado reactivo en selector por rol insuficiente
    Given el usuario posee únicamente el Rol "Operaciones" (sin Rol "Contratos")
    When despliega la lista del selector "¿Qué vas a actualizar?" en el Paso 1
    Then la opción "Términos contractuales, disolución e instalación en vía pública" NO aparece en el menú desplegable (RN-SIT-055)
    And las 9 opciones de propietarios y tenencia física de "Operaciones" se muestran disponibles

  @HU-SIT-008 @validation @negative
  Scenario: Rechazo de fila con monto de renta igual a cero en esquema con renta
    Given el usuario con Rol "Operaciones" procesa la plantilla "Propietario de piso con renta"
    When el archivo contiene una fila con monto de renta "0.00" para el sitio "LI00010"
    And se ejecuta la validación en el Paso 2
    Then la fila es clasificada con estado "ERROR"
    And la columna Observación detalla MSG-SIT-ERR-042: "Monto de renta inválido: Para contratos con renta, el monto debe ser un valor numérico mayor a cero."

  @HU-SIT-008 @validation @negative
  Scenario: Rechazo de fila con fecha de fin anterior a fecha de inicio
    Given el usuario carga una fila con fecha de inicio "15/05/2026" y fecha de fin "10/01/2025"
    When se ejecuta la validación en el Paso 2
    Then la fila se marca con estado "ERROR"
    And la columna Observación muestra MSG-SIT-ERR-044: "Inconsistencia de fechas: La fecha de fin de contrato debe ser posterior a la fecha de inicio de contrato."

  @HU-SIT-008 @validation @negative
  Scenario: Rechazo por razón social no homologada en catálogo corporativo
    Given el archivo contiene en la columna Razón Social el texto "Torrero Pirata S.A.C." no registrado en el maestro
    When se valida el archivo en el Paso 2
    Then la fila se clasifica como "ERROR"
    And se detalla el mensaje MSG-SIT-ERR-046: "Razón social no encontrada: El arrendador ingresado no coincide con el catálogo oficial de empresas homologadas."

  @HU-SIT-008 @via_publica @legal
  Scenario: Actualización masiva de términos contractuales e instalación en vía pública
    Given un usuario con Rol "Contratos" selecciona "Términos contractuales, disolución e instalación en vía pública"
    When carga un archivo con 15 sitios marcando "Instalación en Vía Pública" = "Sí" y régimen de dominio público
    And confirma la importación en el Paso 3
    Then los 15 sitios se actualizan como estaciones emplazadas en vía pública (RN-SIT-054)
    And se emite el evento Kafka "ImportacionMasivaContratosCompletadaEvent"
```

---

## 5. Matriz de Trazabilidad y Firmas

| Elemento | Identificador / Detalle |
| :--- | :--- |
| **Historia Madre / Épica** | `HL-SIT-001` (Gestión Maestra de Sitios e Infraestructura) |
| **Historia Base / Motor** | `HU-SIT-005` (Motor de Importación y Actualización Masiva en 3 Pasos) |
| **Entregable Funcional Detallado** | [`HU-SIT-008-funcional.md`](HU-SIT-008-funcional.md) / [Visor HTML](HU-SIT-008-funcional.html) |
| **Entregable Técnico Detallado** | [`HU-SIT-008-tecnica.md`](HU-SIT-008-tecnica.md) / [Visor HTML](HU-SIT-008-tecnica.html) |
| **Matriz Operacional** | `02_contexto/matrices/matriz_sites_inventory.csv` (Fila 8) |
| **Lead Developer / Arquitecto** | Carlos Alvarado |
| **Estado de Calidad** | Listo para Implementación (DoR Técnico y Funcional Aprobado) |
