---
id: HU-SIT-003
title: "Especificación Funcional: Creación manual de Código Único de Sitio desde Formulario"
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-006
  - RN-SIT-012
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-003 -- Especificación Funcional: Creación manual de Código Único de Sitio desde Formulario

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Módulo:** Códigos Únicos (`/uniquecodes`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se sincroniza y homologa formalmente la taxonomía del rol de usuario en la declaración funcional acorde a los roles operativos del sistema (`Operaciones`, `Administrador`, `Implementador`) y la capacidad habilitante `"Crear Codigo Unico"`. Resto de secciones preservadas íntegramente.

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y navegación por pestañas](#22-solución-funcional-y-navegación-por-pestañas)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Operaciones`, `Administrador` o `Implementador` que posea la capacidad oficial `"Crear Codigo Unico"`  
**Quiero** Registrar manualmente un nuevo Código Único de Sitio mediante una ventana modal interactiva estructurada en tres pestañas (`Resumen`, `Torre` y `Propietario`), completando sus atributos mandatorios y opcionales  
**Para** Incorporar de forma inmediata un nuevo sitio al inventario oficial corporativo con validación integral de integridad de datos maestros, garantizando su disponibilidad para operaciones de despliegue, mantenimiento y control de infraestructura.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En la operación de infraestructura de telecomunicaciones, la incorporación de estaciones al inventario oficial se realiza a través de dos mecanismos: por flujo automatizado derivado del proceso de Búsqueda y Saneamiento (B&S) o mediante alta manual directa por parte de gestores autorizados. Este segundo caso resulta indispensable para registrar sitios existentes previamente no integrados, regularizaciones prediales urgentes o infraestructura proveniente de adquisiciones corporativas que requieren registro inmediato sin esperar el ciclo completo de B&S.

La creación manual exige un control estricto para evitar inconsistencias territoriales, duplicidades de nombres o parametrizaciones erróneas en las estructuras soportantes y contratos de tenencia.

### 2.2 Solución funcional y navegación por pestañas
El usuario autorizado accede a la grilla general de Códigos Únicos (`HU-SIT-001`) y acciona el botón primario **"NUEVO"**. El sistema abre una ventana modal interactiva organizada en tres pestañas horizontales:

1. **Pestaña 1 - Resumen:**
   - *Situación del Sitio:* Muestra el `Estado Global` y la `Operatividad Global`. En el flujo de creación se encuentran bloqueados para edición manual y se derivan automáticamente del estado de requerimiento de alta y la fecha de puesta en servicio (`RN-SIT-002`, `RN-SIT-020`).
   - *Estación General:* Permite configurar switches de `Código único similar`, `Reubicación` y `Ran sharing` (inactivos por defecto). Exige el `Nombre de Estación` (en mayúsculas obligatorias, con botón interactivo "GENERAR NOMBRES" para sugerir nomenclatura corporativa, `RN-SIT-006`), `Tipo de estación` (catálogo oficial de 9 valores: `EB`/`EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`), `Código MTC` (opcional), `Medio Tx` (Fibra Óptica, Satelital, Microondas, Sin Plan), `Fecha de Baja de Sitio` (datepicker bloqueado inicialmente), `Tipo de Adquisición` (Propio, OIMR) y `Propietario Servicio` (razón social titular del servicio).
   - *Estación Móvil (Condicional, `RN-SIT-024`):* Se habilita y exige exclusivamente cuando el `Tipo de estación` es `EB`/`EBC` o `HBTS`. En caso contrario (`CATV`, `CAV`, `LOCAL`, etc.) la sección se desactiva, limpia y exime de obligatoriedad. Contiene el selector `Estado de Requerimiento de Alta` (controla la habilitación de fechas y estados, `RN-SIT-020`), `Última Fecha de Tráfico`, `Fecha Inicial de Puesta en Servicio (P.E.S.)` (obligatoria si el estado es 'Finalizado implementación', `MSG-SIT-ERR-008`) y `Fecha Trunco`.
   - *Ubicación Territorial:* Dirección del predio, `Latitud` y `Longitud` en formato decimal con punto sin comas (`RN-SIT-013`), selectores en cascada jerárquica: Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado (`RN-SIT-014`). Al seleccionar el Centro Poblado se calculan automáticamente en modo solo lectura el `Código Ubigeo` (10 dígitos INEI) y el `Tipo de zona` (`URBANA`/`RURAL`, `RN-SIT-015`). Además incluye el campo entero `M.S.N.M.` y el switch informativo `¿Alrededor centro penitenciario?`.

2. **Pestaña 2 - Torre:**
   - `Ubicación de torre`: Selector con opciones `INDOOR` y `OUTDOOR` (`RN-SIT-025`). Si se selecciona `INDOOR`, se deshabilitan y limpian `Clasificación de torre` y `Tipo de torre`. Si es `OUTDOOR`, se habilitan y vuelven obligatorios.
   - `Clasificación de torre`: Opciones `GREENFIELD`, `ROOFTOP`, `MOVIL`. Condiciona el campo `Altura de edificio (m)` (`RN-SIT-026`): si es `GREENFIELD`, la altura de edificio se deshabilita y limpia; si es `ROOFTOP` o `MOVIL`, pasa a ser estrictamente obligatoria.
   - `Tipo de torre`: Catálogo oficial de 10 opciones de soporte estructural (`Autosoportada`, `Mástil`, `Arriostrada`, `Poste`, `Monopolo`, `Ventada`, `Biposte`, `Fast Site`, `Monoposte`, `Templeteada`).
   - `Altura de torre (m)`: Numérico decimal en metros (obligatorio).
   - `Altura de edificio (m)`: Numérico decimal en metros (obligatorio condicional si `ROOFTOP`/`MOVIL`).
   - `Mimetizado tipo` y `Mimetizado`: Cascada de mimetización estructural (`RN-SIT-016`). Si se elige `NO REQUIERE`, el selector secundario se fija en `NO APLICA`.

3. **Pestaña 3 - Propietario:**
   - *Términos Contractuales:* Checkboxes de `Instalación en Vía Pública` e `Instalación Equipos por Torrero`, y selector `Tipo de Gerencia` (`B2B`, `B2C`).
   - *Matriz por Componente:* Desglose para cinco componentes:
     1. `Infraestructura`: Indicativo Renta (`Con renta`/`Sin renta`), Tipo de Adquisición (`Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`), Clasificación tercero (`RN-SIT-017`, habilitado y exigido únicamente si Adquisición es `Tercero`) y Razón Social de la Empresa.
     2. `Piso`: Mismos atributos contractuales más el switch de `Subarrendamiento`.
     3. `Servidumbre de Paso`: Tipo de Adquisición y Clasificación tercero condicional.
     4. `Suministro Eléctrico`: Tipo de Adquisición, Razón Social, Empresa de suministro eléctrico (catálogo de 25 concesionarias), N° de Suministro, Tarifa regulada (catálogo de 11 opciones), Local S.E. y Potencia Contratada (kW).
     5. `Espacio Adicional`: Indicativo Renta (`Con renta`/`Sin renta`).

4. **Acciones del Formulario:**
   - Botón **"GUARDAR"**: Ejecuta la validación transversal e integral de las tres pestañas (`RN-SIT-018`). Si no hay errores, persiste el sitio, cierra el modal, muestra la notificación Toast de confirmación (`MSG-SIT-SUC-001`) y actualiza la grilla mostrando el nuevo registro en la primera fila. Si existen errores, bloquea la acción, emite el banner `MSG-SIT-ERR-005` y resalta los controles pendientes en rojo.
   - Botón **"CANCELAR"** y Cruz de Cierre (`✖`): Cierra el modal. Si el usuario modificó algún campo, despliega el diálogo de confirmación `MSG-SIT-CNF-001` para prevenir pérdida accidental de datos.

### 2.3 Delimitación estricta de alcance
- **Incluido:** Registro manual integral desde la grilla, validaciones reactivas en cliente, generación de correlativo unívoco departamental, asignación reactiva de situación y refresco automático de la grilla.
- **Excluido:** Edición manual de Estado y Operatividad en creación (reservado para modificación posterior), creación originada desde flujos TSS/FVT de Búsqueda y Saneamiento (otra historia), disolución contractual y modificaciones técnicas posteriores.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código de Regla | Nombre Canónico | Tipo | Comportamiento Funcional Esperado |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-001`** | Validación de generación de código único | Backend | El Código Único correlativo se genera automáticamente con prefijo departamental de 2 letras y 5 dígitos (ej. `LI00045`). Requiere departamento válido (`MSG-SIT-ERR-001`). |
| **`RN-SIT-002`** | Situación de un código único | Transición | `Estado Global` y `Operatividad Global` nacen como `Inactivo`/`Inoperativo` salvo que en estación móvil se seleccione 'Finalizado implementación' con Fecha P.E.S. válida. |
| **`RN-SIT-006`** | Identificación unívoca de nombre de estación | Validación | El `Nombre de Estación` debe ser único en el sistema. Colisión rechaza guardado con `MSG-SIT-ERR-007`. |
| **`RN-SIT-012`** | Control de acceso y permiso de creación | Seguridad RBAC | El botón "NUEVO" solo es visible y accionable para perfiles con permiso `crear codigo unico` (Administrador y Creador C.U.). |
| **`RN-SIT-013`** | Formato decimal de coordenadas geográficas | Validación | `Latitud` y `Longitud` admiten exclusivamente números decimales con punto (`.`). No admiten comas (`,`) ni caracteres inválidos (`MSG-SIT-ERR-006`). |
| **`RN-SIT-014`** | Cascada jerárquica geográfica | Formulario | Cascada obligatoria: Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado. Al cambiar un nivel superior se limpian los dependientes. |
| **`RN-SIT-015`** | Autocálculo territorial de ubigeo y zona | Integridad | Al elegir Centro Poblado se completan en solo lectura el código Ubigeo de 10 dígitos y el tipo de zona (`URBANA`/`RURAL`). |
| **`RN-SIT-016`** | Dependencia y bloqueo de mimetizado | Cascada | `Mimetizado` depende de `Mimetizado tipo`. Si se selecciona `NO REQUIERE`, se fija automáticamente en `NO APLICA`. |
| **`RN-SIT-017`** | Habilitación condicional clasificación tercero | Reactividad | En componentes de propietario, `Clasificación tercero` se habilita y exige únicamente si `Tipo de Adquisición = Tercero`. |
| **`RN-SIT-018`** | Validación integral multi-pestaña al guardar | Bloqueante | Al presionar GUARDAR se valida la totalidad de campos obligatorios en las 3 pestañas. Ante omisiones se bloquea con `MSG-SIT-ERR-005`. |
| **`RN-SIT-020`** | Reactividad por requerimiento de alta | Lógica de Estado | Gobierna el ciclo de vida inicial y habilitación de fechas según el estado de alta seleccionado en capa móvil. |
| **`RN-SIT-024`** | Condicionalidad de estación móvil por tipo | Reactividad | La sección `Estación Móvil` aplica únicamente si `Tipo de estación` es `EB`/`EBC` o `HBTS`. Para otros tipos queda deshabilitada y exenta. |
| **`RN-SIT-025`** | Reactividad torre según ubicación Indoor/Outdoor | Reactividad | Si `Ubicación = INDOOR`, se deshabilitan y limpian `Clasificación` y `Tipo de torre`. Si es `OUTDOOR`, se exigen obligatoriamente. |
| **`RN-SIT-026`** | Obligatoriedad y formato de altura de edificio | Reactividad | Si `Clasificación = GREENFIELD`, `Altura edificio` no aplica y se limpia. Si es `ROOFTOP` o `MOVIL`, es mandatoria en metros decimales. |
| **`RN-GLO-002`** | Seguridad y autenticación en capa de sesión | Seguridad | Sesión autenticada con token JWT vigente y claims correspondientes. |

### Catálogo de Mensajes de la Historia

| Código | Tipo | Mensaje Oficial | Disparador Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-001`** | Éxito | `El Código Único {nombre_estacion} ha sido registrado exitosamente.` | Persistencia exitosa del nuevo sitio y cierre de modal. |
| **`MSG-SIT-ERR-001`** | Error | `El departamento {nombre_departamento} no existe en el maestro de departamentos.` | Fallo de validación al generar prefijo de código único. |
| **`MSG-SIT-ERR-005`** | Error | `Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario.` | Banner superior cuando hay campos mandatorios vacíos en cualquiera de las 3 pestañas. |
| **`MSG-SIT-ERR-006`** | Error | `El formato de coordenadas es inválido. Use formato decimal con punto (.) ej. -12.345678.` | Detección de comas o letras en coordenadas de latitud/longitud. |
| **`MSG-SIT-ERR-007`** | Error | `El nombre de estación o código único ya se encuentra registrado en el inventario.` | Colisión de nombre de estación unívoco contra registros existentes. |
| **`MSG-SIT-ERR-008`** | Error | `La Fecha Inicial de Puesta en Servicio (P.E.S.) es obligatoria cuando el estado de requerimiento de alta es 'Finalizado implementación'.` | Omisión de fecha PES obligatoria para estado finalizado. |
| **`MSG-SIT-CNF-001`** | Confirmación | `¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario.` | Al presionar CANCELAR o botón de cierre con campos completados. |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Grilla de Códigos Únicos"]) --> ValidaPermiso{"¿Posee permiso<br>'crear codigo unico'?"}
    
    ValidaPermiso -- "No" --> SinAcceso["Botón NUEVO no se visualiza en la interfaz"]
    SinAcceso --> FinSinAcceso(["🔴 Fin"])
    
    ValidaPermiso -- "Sí" --> ClicNuevo["Usuario pulsa botón 'NUEVO'"]
    ClicNuevo --> AbreModal["Sistema abre Modal de Creación en Pestaña 1: Resumen"]
    
    AbreModal --> LlenarResumen["Completa Estación General, Ubicación y Estación Móvil"]
    LlenarResumen --> EvaluaTipo{"¿Tipo de Estación es EB/EBC o HBTS?"}
    
    EvaluaTipo -- "Sí" --> SeccMovilActiva["Sección Estación Móvil requerida: Selecciona Estado de Alta y Fechas"]
    EvaluaTipo -- "No" --> SeccMovilInactiva["Sección Estación Móvil deshabilitada y limpia"]
    
    SeccMovilActiva --> CascadaGeo["Selecciona Departamento -> Provincia -> Distrito -> Centro Poblado"]
    SeccMovilInactiva --> CascadaGeo
    
    CascadaGeo --> AutocalculoUbigeo["Sistema resuelve en solo lectura: Código Ubigeo (10 dígitos) y Tipo de Zona"]
    
    AutocalculoUbigeo --> ClicTorre["Usuario navega a Pestaña 2: Torre"]
    ClicTorre --> SelecIndoor{"¿Ubicación de torre es INDOOR?"}
    
    SelecIndoor -- "Sí" --> BloqueaClasif["Clasificación, Tipo de Torre y Altura Edificio deshabilitados"]
    SelecIndoor -- "No" --> HabilitaClasif["Habilita Clasificación y Tipo de Torre"]
    HabilitaClasif --> EvaluaClasif{"¿Clasificación es ROOFTOP o MOVIL?"}
    
    EvaluaClasif -- "Sí" --> AlturaEdificioReq["Altura de Edificio (m) OBLIGATORIA"]
    EvaluaClasif -- "No" --> AlturaEdificioDesc["Altura de Edificio deshabilitada y limpia"]
    
    BloqueaClasif --> Mimetizado["Configura Altura Torre y Cascada de Mimetizado"]
    AlturaEdificioReq --> Mimetizado
    AlturaEdificioDesc --> Mimetizado
    
    Mimetizado --> ClicPropietario["Usuario navega a Pestaña 3: Propietario"]
    ClicPropietario --> LlenarPropietario["Completa Términos Contractuales y Matriz de Componentes"]
    
    LlenarPropietario --> ClicGuardar["Usuario pulsa botón 'GUARDAR'"]
    ClicGuardar --> ValidacionIntegral{"¿Todas las pestañas tienen campos válidos?"}
    
    ValidacionIntegral -- "No" --> MuestraErrores["Bloquea persistencia, emite MSG-SIT-ERR-005 y resalta controles en rojo"]
    MuestraErrores --> LlenarResumen
    
    ValidacionIntegral -- "Sí" --> ValidaUnicidad{"¿Nombre de Estación es único en backend?"}
    ValidaUnicidad -- "No" --> ErrorColision["Retorna MSG-SIT-ERR-007: Nombre de estación ya registrado"]
    ErrorColision --> LlenarResumen
    
    ValidaUnicidad -- "Sí" --> PersisteSitio["Backend genera Código Único correlativo [DP][00001] y persiste datos"]
    PersisteSitio --> CierraModal["Cierra modal interactivo y retorna a grilla"]
    CierraModal --> RefrescaGrilla["Inserta nuevo sitio en la primera fila de la tabla"]
    RefrescaGrilla --> ToastExito["Muestra notificación Toast verde: MSG-SIT-SUC-001"]
    ToastExito --> FinExito(["🟢 Fin: Sitio Registrado en Inventario"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Barra de Acciones Superior (Punto de Entrada en Grilla)
- Botón **"NUEVO"**: Botón primario azul/púrpura corporativo ubicado a la izquierda de la barra de acciones superior, al costado de los filtros y exportadores. Solo visible si el usuario tiene permiso `crear codigo unico` (`RN-SIT-012`).

### 5.2 Estructura del Modal de Creación
- **Cabecera del Modal:** Título "Nuevo Código Único", botón cruz de cierre `✖` a la derecha.
- **Navegador de Pestañas Horizontales:**
  - Pestaña 1: `Resumen` (activa al abrir).
  - Pestaña 2: `Torre`.
  - Pestaña 3: `Propietario`.
  - Badge numérico rojo o punto indicador sobre la pestaña si contiene errores de validación tras pulsar GUARDAR.
- **Pie del Modal (Footer):**
  - Botón secundario **"CANCELAR"** (a la izquierda o derecha secundaria).
  - Botón primario **"GUARDAR"** (a la derecha).

### 5.3 Controles por Pestaña
1. **Pestaña Resumen:**
   - Switches bloqueados en creación: `Estado Global: INACTIVO` y `Operatividad Global: INOPERATIVO`.
   - Switches funcionales: `Código único similar`, `Reubicación`, `Ran sharing`.
   - Input de texto con botón lateral: `Nombre de Estación` [Mayúsculas automáticas] + [ GENERAR NOMBRES ].
   - Selectores: `Tipo de estación` (9 tipos), `Medio Tx` (4 tipos), `Tipo de Adquisición` (Propio / OIMR), `Propietario Servicio`.
   - Sección reactiva `Estación Móvil`: `Estado de Requerimiento de Alta` (dropdown reactivo), Datepickers de `Última Fecha Tráfico`, `Fecha Inicial P.E.S.` y `Fecha Trunco`.
   - Bloque `Ubicación`: Input dirección, Coordenadas latitud/longitud decimales, Selectores dependientes Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado, Inputs de solo lectura para `Código Ubigeo` (10 dígitos) y `Tipo de Zona`, Input entero `M.S.N.M.` y Switch `¿Alrededor centro penitenciario?`.
2. **Pestaña Torre:**
   - Selectores: `Ubicación de torre` (`INDOOR`/`OUTDOOR`), `Clasificación de torre` (`GREENFIELD`/`ROOFTOP`/`MOVIL`), `Tipo de torre` (10 tipos).
   - Inputs numéricos: `Altura de torre (m)` y `Altura de edificio (m)` (ambos con dos decimales).
   - Cascada: `Mimetizado tipo` (5 opciones) $\rightarrow$ `Mimetizado` (opciones dependientes o `NO APLICA`).
3. **Pestaña Propietario:**
   - Checkboxes: `Instalación en Vía Pública`, `Instalación Equipos por Torrero`.
   - Selector: `Tipo de Gerencia` (`B2B`, `B2C`).
   - Matriz de 5 componentes (Infraestructura, Piso, Servidumbre, Suministro Eléctrico, Espacio Adicional) con sus respectivos tipos de adquisición, clasificaciones de tercero condicionales y empresas de suministro eléctrico (25 concesionarias).

---

## 6. Posibles Escenarios Operativos

| ID Escenario | Tipología de Sitio | Ubicación de Torre | Estado de Requerimiento de Alta | Comportamiento Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **ESC-01** | Celular Móvil (`EBC`) | OUTDOOR / GREENFIELD | Finalizado implementación | Pestaña Móvil obligatoria. Exige Fecha P.E.S. El sitio nace Activo y Operativo. Altura edificio deshabilitada. |
| **ESC-02** | Celular Móvil (`HBTS`) | OUTDOOR / ROOFTOP | En proceso de implementación | Pestaña Móvil obligatoria. Fechas P.E.S. y tráfico deshabilitadas. El sitio nace Inactivo e Inoperativo. Altura de edificio estrictamente obligatoria. |
| **ESC-03** | Estación Fija (`LOCAL` o `CATV`) | OUTDOOR / GREENFIELD | No aplica (sección móvil inactiva) | Pestaña Móvil deshabilitada y limpia. No requiere estado de alta ni fechas móviles. Nace Inactivo/Inoperativo por defecto. |
| **ESC-04** | Cualquier tipo | INDOOR | N/A según tipo de estación | Clasificación de torre, Tipo de torre y Altura de edificio se deshabilitan y limpian. Exento de alturas de edificio. |
| **ESC-05** | Celular Móvil (`EBC`) | OUTDOOR / GREENFIELD | Trunco en B&S | Habilita opcionalmente Fecha Trunco. Nace Inactivo e Inoperativo. |

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Creación manual de Código Único de Sitio desde Formulario Modal

  Background:
    Given el usuario se encuentra autenticado en el sistema con credenciales válidas
    And posee un rol con el permiso "crear codigo unico" asignado en su token de sesión
    And se ubica en la grilla principal de Códigos Únicos

  @HU-SIT-003 @smoke @happy_path
  Scenario: Creación exitosa de un Código Único de tipo EB Outdoor Greenfield en Lima
    Given el usuario pulsa el botón primario "NUEVO" en la barra de acciones superior
    Then el sistema despliega el formulario modal posicionado en la pestaña "Resumen"
    When el usuario ingresa en Estación General:
      | Campo | Valor |
      | Nombre de Estación | LIMA_SURCO_OVALO_1 |
      | Tipo de estación | EBC |
      | Medio Tx | FIBRA ÓPTICA |
      | Tipo de Adquisición | Propio |
      | Propietario Servicio | INTEGRATEL PERU S.A.A. |
    And en la sección Estación Móvil selecciona:
      | Campo | Valor |
      | Estado de Requerimiento de Alta | Finalizado implementación |
      | Fecha Inicial P.E.S. | 02/10/2026 |
    And en Ubicación completa la dirección "Av. Santiago de Surco 450", Latitud "-12.145678", Longitud "-76.987654", Departamento "LIMA", Provincia "LIMA", Distrito "SANTIAGO DE SURCO", Centro Poblado "SANTIAGO DE SURCO" y MSNM "75"
    Then el sistema autocalcula el Código Ubigeo de 10 dígitos y el Tipo de Zona "URBANA" en modo solo lectura
    When el usuario navega a la pestaña "Torre" y completa:
      | Campo | Valor |
      | Ubicación de torre | OUTDOOR |
      | Clasificación de torre | GREENFIELD |
      | Tipo de torre | Autosoportada |
      | Altura de torre (m) | 35.00 |
      | Mimetizado tipo | NO REQUIERE |
    Then el selector "Mimetizado" se bloquea en la opción "NO APLICA"
    And el campo "Altura de edificio (m)" permanece deshabilitado y vacío
    When el usuario navega a la pestaña "Propietario" y completa:
      | Componente | Indicativo Renta | Tipo Adquisición | Razón Social Empresa |
      | Infraestructura | Sin renta | Propio | INTEGRATEL PERU S.A.A. |
      | Piso | Sin renta | Propio | INTEGRATEL PERU S.A.A. |
    And pulsa el botón "GUARDAR"
    Then el sistema valida exitosamente las tres pestañas
    And persiste la información generando el Código Único con prefijo "LI" (ej. "LI00045")
    And asigna Estado Global "ACTIVO" y Operatividad Global "OPERATIVO"
    And cierra la ventana modal retornando a la grilla general
    And inserta el nuevo sitio en la primera fila de la tabla
    And despliega una notificación Toast verde con el mensaje "El código unico se ha creado correctamente." (MSG-SIT-SUC-001)

  @HU-SIT-003 @validation @negative
  Scenario: Bloqueo de persistencia y emisión de alerta por omisión de campos mandatorios
    Given el usuario tiene abierto el formulario modal de nuevo sitio
    When completa únicamente los campos requeridos de la pestaña "Resumen"
    And deja vacíos los campos obligatorios de la pestaña "Torre" y "Propietario"
    And pulsa el botón "GUARDAR"
    Then el sistema bloquea el envío de la petición al backend
    And muestra un banner superior de error con el mensaje "Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario." (MSG-SIT-ERR-005)
    And resalta con contorno rojo los controles vacíos en las pestañas "Torre" y "Propietario"
    And el modal permanece abierto en la pantalla

  @HU-SIT-003 @reactivity @torre
  Scenario: Comportamiento reactivo al alternar ubicación de torre entre Outdoor e Indoor
    Given el usuario se encuentra en la pestaña "Torre"
    When selecciona "INDOOR" en el campo "Ubicación de torre"
    Then los selectores "Clasificación de torre" y "Tipo de torre" se deshabilitan inmediatamente y se limpian
    And el campo "Altura de edificio (m)" se bloquea y se vacía
    When el usuario cambia la opción a "OUTDOOR"
    Then los selectores "Clasificación de torre" y "Tipo de torre" se habilitan y adquieren carácter obligatorio

  @HU-SIT-003 @reactivity @alturas
  Scenario: Exigencia obligatoria de altura de edificio para clasificación Rooftop
    Given el usuario selecciona "OUTDOOR" en ubicación de torre
    When selecciona "ROOFTOP" en "Clasificación de torre"
    Then el campo "Altura de edificio (m)" se habilita para edición
    And pasa a ser un campo estrictamente obligatorio
    When el usuario intenta guardar el formulario con dicho campo vacío
    Then el sistema bloquea el guardado y resalta el campo de altura de edificio en rojo

  @HU-SIT-003 @reactivity @estacion_movil
  Scenario: Deshabilitación de sección Estación Móvil para tipo de estación Fija (CATV)
    Given el usuario se encuentra en la pestaña "Resumen"
    When selecciona "CATV" en el selector "Tipo de estación"
    Then la sección "Estación Móvil" se desactiva y limpia todos sus selectores y datepickers
    And el usuario puede proceder al guardado sin completar datos de requerimiento de alta

  @HU-SIT-003 @validation @coordenadas
  Scenario: Rechazo de coordenadas geográficas con formato de coma
    Given el usuario ingresa en Latitud el valor "-12,123456" con separador coma
    When pulsa el botón "GUARDAR"
    Then el sistema bloquea la persistencia
    And despliega el mensaje de error "El formato de coordenadas es inválido. Use formato decimal con punto (.) ej. -12.345678." (MSG-SIT-ERR-006)

  @HU-SIT-003 @conflict @negative
  Scenario: Rechazo por duplicidad de Nombre de Estación existente
    Given existe previamente un sitio registrado con Nombre de Estación "AREQUIPA_MIRAFLORES_1"
    When el usuario ingresa "AREQUIPA_MIRAFLORES_1" en el campo Nombre de Estación y pulsa "GUARDAR"
    Then el backend rechaza la solicitud retornando error de conflicto
    And la interfaz despliega el mensaje "El nombre de estación o código único ya se encuentra registrado en el inventario." (MSG-SIT-ERR-007)

  @HU-SIT-003 @security @negative
  Scenario: Restricción de interfaz para usuario sin permiso de creación
    Given un usuario autenticado cuyo rol no contiene el permiso "crear codigo unico"
    When visualiza la grilla de Códigos Únicos
    Then la barra de acciones superior no renderiza el botón "NUEVO"
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Referencia Visual 01: Pestaña 'Resumen' con Datos Generales, Operatividad, Coordenadas y Cascada UBIGEO
* **Archivo local:** [`assets/HU-SIT-003-ref01-formulario-resumen.png`](assets/HU-SIT-003-ref01-formulario-resumen.png)  
* **Descripción Funcional:** Muestra la pestaña inicial `Resumen` del modal de creación, con los bloques de situación inicial (switches bloqueados), campos generales de la estación con botón "GENERAR NOMBRES", estado de requerimiento de alta y el formulario de ubicación territorial con coordenadas y autocompletado de UBIGEO.

### 8.2 Referencia Visual 02: Pestaña 'Torre' con Alturas, Tipos y Mimetizado
* **Archivo local:** [`assets/HU-SIT-003-ref02-formulario-torre.png`](assets/HU-SIT-003-ref02-formulario-torre.png)  
* **Descripción Funcional:** Muestra la pestaña `Torre` con selectores de ubicación (INDOOR/OUTDOOR), clasificación (GREENFIELD/ROOFTOP), catálogo de 10 tipos de soporte estructural, inputs de altura de torre/edificio y la regla de mimetizado condicional.

### 8.3 Referencia Visual 03: Pestaña 'Propietario' con Matriz de Tenencia y Suministro Eléctrico
* **Archivo local:** [`assets/HU-SIT-003-ref03-formulario-propietario.png`](assets/HU-SIT-003-ref03-formulario-propietario.png)  
* **Descripción Funcional:** Muestra la pestaña `Propietario` con los términos contractuales (checkboxes y gerencia B2B/B2C) y el desglose de titularidad por componentes (Infraestructura, Piso, Servidumbre, Suministro Eléctrico con 25 concesionarias y Espacio Adicional).

### 8.4 Referencia Documental de Selectores Maestros
* **Archivo local:** [`assets/catalogo_selectores_formulario_codigos_unicos.md`](assets/catalogo_selectores_formulario_codigos_unicos.md)  
* **Descripción Funcional:** Catálogo consolidado de valores maestros para los 16 dropdowns y componentes dependientes del formulario de creación de códigos únicos.

---

## 9. Dependencias Funcionales

- **Dependencias Previas:**
  - `HU-SIT-001` (Consulta y Listado de Códigos Únicos): Grilla principal donde reside el botón "NUEVO" y donde se inserta el sitio registrado.
  - Dominio `usuarios`: Catálogo de roles, asignación del permiso `crear codigo unico` y token de autenticación.
  - Maestros territoriales: API/Catálogo nacional de Ubigeo INEI (Departamentos, Provincias, Distritos y Centros Poblados).
- **Impacto Posterior:**
  - `HU-SIT-002` (Consultar Detalle de Sitio): El sitio recién creado queda disponible de inmediato para consulta completa en modo solo lectura.
  - Módulos de Obras y Despliegue: El nuevo Código Único puede ser seleccionado para asociación de Itemplan y ejecución de obras.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional
- [x] Reglas de negocio `RN-SIT-001`, `RN-SIT-002`, `RN-SIT-006`, `RN-SIT-012`, `RN-SIT-013`, `RN-SIT-014`, `RN-SIT-015`, `RN-SIT-016`, `RN-SIT-017`, `RN-SIT-018`, `RN-SIT-020`, `RN-SIT-024`, `RN-SIT-025`, `RN-SIT-026` y `RN-GLO-002` validadas con el Product Owner.
- [x] Catálogo de mensajes `MSG-SIT` formalizado en glosario sin textos hardcodeados.
- [x] Mockups y evidencias visuales As-Is inspeccionados y mapeados para las 3 pestañas.
- [x] Casuísticas de reactividad (Indoor vs Outdoor, Greenfield vs Rooftop, Celular vs No Celular) documentadas.
- [x] Criterios Gherkin BDD estructurados cubriendo casos positivos, negativos, de reactividad y de seguridad.

### Definition of Done (DoD) Funcional
- [ ] Implementación de formulario modal reactivo en 3 pestañas sin recarga de pantalla.
- [ ] Validaciones multi-pestaña operando en cliente y backend con resaltado visual de errores.
- [ ] Generación automática y unívoca de Código Único departamental comprobada.
- [ ] Pruebas BDD de aceptación ejecutadas satisfactoriamente por el equipo de QA.
- [ ] Validación de permisos RBAC para visibilidad del botón "NUEVO" y consumo de API.
- [ ] Aprobación formal del Product Owner tras demo en ambiente de Staging.
