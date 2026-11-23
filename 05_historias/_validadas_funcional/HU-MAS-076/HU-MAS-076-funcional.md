# HU-MAS-076: Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS
## Especificación Funcional

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal de Requerimiento
* **Como:** Gestor de Integratel o Analista GETEC de Más Despliegue,
* **Quiero:** Consultar en una grilla interactiva el inventario completo de elementos PEP 1 originados en el módulo Project System (PS) de SAP WBS, auditando su origen presupuestal, montos iniciales, montos temporales y estado de situación operativa,
* **Para:** Verificar con total transparencia técnica y financiera la existencia y disponibilidad de fondos de inversión CAPEX en Más Despliegue antes de proceder a su parametrización en bolsas presupuestales o vinculación a proyectos de obra.

### 1.2 Propósito Estratégico y Justificación de Negocio
En el modelo operativo de despliegue de infraestructura, los fondos de inversión son autorizados y aprovisionados inicialmente por la Dirección de Finanzas corporativa en SAP ERP mediante estructuras WBS de Proyecto (elementos PEP). 

Antes de que un elemento PEP 1 pueda ser seleccionado y configurado como Bolsa PEP en el sistema de gestión de obras de Más Despliegue, los gestores técnicos y analistas financieros necesitan auditar la lista de elementos disponibles originados en SAP, certificando que los montos iniciales y temporales registrados coinciden con los techos contractuales vigentes y que su situación contable permite el consumo presupuestal.

---

## 2. Alcance Operativo y Bounded Context

### 2.1 Bounded Context y Dominio
* **Dominio Funcional:** Más Despliegue (`mas_despliegue`).
* **Subdominio / Bounded Context:** Administrativo / Presupuesto y Finanzas CAPEX (`presupuesto`).
* **Módulo Operativo:** PEP Disponibles SAP WBS (`pep_disponibles`).
* **Flujo Maestro:** `FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES` (Presupuesto - PEP Disponibles SAP WBS).

### 2.2 Fronteras del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance (In Scope):**
  * Consulta paginada y reactiva del catálogo de elementos PEP 1 originados en SAP.
  * Visualización de atributos clave: Origen presupuestal, Código PEP 1, Monto Inicial, Monto Temporal y Situación operativa (`LIBERADO`, `BLOQUEADO`, `CERRADO`).
  * Filtro dinámico por origen y por situación operativa.
  * Formateo numérico en Soles (PEN) con dos decimales y semáforo visual de situación.
  * Notificación informativa de resultados totales.
* **Fuera del Alcance (Out of Scope):**
  * Búsqueda reactiva instantánea por autocompletado en caliente (atendido en `HU-MAS-077`).
  * Creación y asignación de bolsas PEP (atendido en `HU-MAS-049` a `HU-MAS-052`).
  * Asignación de margen de maniobra (gobernado en `HU-MAS-074`).
  * Modificación de importes directamente en los libros de SAP ERP.

---

## 3. Desglose Exhaustivo de Componentes de Interfaz

### 3.1 Estándar de Controles UI
La consola adopta el estándar institucional y la nomenclatura canónica de controles:

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa | Comportamiento y Validación |
| :--- | :--- | :---: | :--- | :--- |
| `pnlFiltrosPepOrigen` | Panel Contenedor | **Sí** | Aloja los controles de búsqueda superior y filtros. | Tarjeta superior con layout responsivo. |
| `cboFiltroOrigenPep` | Selector Desplegable | **No** | Filtra por fuente u origen presupuestal del PEP. | Lista de orígenes reportados en SAP; opción "Todos". |
| `cboFiltroSituacionPep` | Selector Desplegable | **No** | Filtra por situación operativa del PEP. | Opciones: `LIBERADO`, `BLOQUEADO`, `CERRADO`, `Todos`. |
| `btnFiltrarPepOrigen` | Botón Principal | **Sí** | Ejecuta la consulta filtrada en base de datos. | Activa spinner y refresca `tblPepsOrigen`. |
| `btnLimpiarFiltrosPepOrigen` | Botón Secundario | **No** | Restablece los filtros a su estado inicial. | Limpia selectores y recarga el listado completo. |
| `tblPepsOrigen` | Grilla de Datos | **Sí** | Despliega los elementos PEP disponibles originados en SAP. | Tabla paginada (10, 25, 50, 100), ordenamiento y badges semánticos. |
| `lblItemNumero` | Etiqueta en Fila | **Sí** | Número ordinal correlativo de fila en la grilla. | Conteo correlativo ascendente. |
| `lblOrigenPep` | Etiqueta en Fila | **Sí** | Muestra el origen presupuestal registrado en SAP. | Texto descriptivo (ej. `NACIONAL`, `REGIONAL`). |
| `lblPep1` | Etiqueta en Fila | **Sí** | Código oficial del elemento PEP 1 WBS. | Monospace destacado (ej. `P-2026-001-01`). |
| `lblMontoInicialSap` | Etiqueta Monetaria | **Sí** | Techo inicial asignado en SAP al crearse el PEP. | Formato moneda `S/ #,##0.00`. |
| `lblMontoTemporalSap` | Etiqueta Monetaria | **Sí** | Saldo temporal o remanente disponible en SAP. | Formato moneda `S/ #,##0.00`; color condicional según saldo. |
| `bdgSituacionPep` | Badge Semántico | **Sí** | Indicador de la situación operativa del PEP en SAP. | Verde (`LIBERADO`), rojo (`BLOQUEADO`), gris (`CERRADO`). |
| `spnCargandoPepOrigen` | Indicador de Progreso | **No** | Informa el procesamiento de consulta asíncrona. | Spinner visual sobre la grilla durante la obtención de datos. |
| `tstNotificacionPepOrigen` | Notificación Toast | **No** | Despliega notificaciones de éxito o advertencias del sistema. | Toast temporal en la esquina superior derecha (`MSG-MAS-SUC-076`). |

---

## 4. Reglas de Negocio Oficiales y Mensajería del Sistema

### 4.1 Catálogo de Reglas de Negocio (SSOT)
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):**  
  Los elementos PEP 1 visualizados representan estructuras WBS de capitalización CAPEX. Quedan excluidos de imputaciones operativas corrientes OPEX.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):**  
  Un elemento PEP 1 solo es susceptible de ser asignado a una Bolsa PEP si su estado de situación es `LIBERADO` y su Monto Temporal es estrictamente mayor a cero ($> 0$).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal en Tiempo Real):**  
  El inventario de PEPs refleja la disponibilidad contable sincronizada desde SAP ERP para el direccionamiento presupuestal de compras.
* **`RN-GLO-001` (Auditoría Inmutable de Transacciones):**  
  Todo acceso y consulta al inventario WBS queda registrado con usuario y timestamp en la bitácora de auditoría.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):**  
  Exige sesión activa y posesión del permiso de lectura correspondiente (`ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`).

### 4.2 Mensajería Oficial del Sistema
* `MSG-MAS-SUC-076`: *"Inventario de PEPs origen SAP consultado exitosamente. Se encontraron {total} registros."*  
  *Tipo:* Notificación Toast Verde (Informativo).
* `MSG-MAS-POR-001`: *"Su sesión ha expirado, ingrese nuevamente."*  
  *Tipo:* Alerta de Sesión (Seguridad).
* `MSG-MAS-POR-002`: *"Error al consultar los PEPs disponibles en el sistema."*  
  *Tipo:* Notificación de Error Interno.
* `MSG-MAS-ERR-076`: *"No se encontraron elementos PEP origen para los criterios especificados."*  
  *Tipo:* Alerta de Búsqueda Vacía.

---

## 5. Flujo Operativo y Navegación Paso a Paso

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Acceso a la Consola de PEPs Disponibles"]
        A(["🟢 Inicio: Acceso a PEPs Disponibles"]) --> B{"❓ ¿Sesión Activa y Permiso?"}
        B -- "No" --> C["🔴 Error MSG-MAS-POR-001"]
        B -- "Sí" --> D["Cargar Consola: /presupuesto/pep-disponibles"]
    end

    subgraph Paso2 ["Paso 2: Carga y Consulta de Inventario WBS"]
        D --> E["Recuperar Elementos PEP Origen Sincronizados de SAP"]
        E --> F["Formatear Montos Monetarios y Evaluar Badges de Situación"]
        F --> G["Renderizar Grilla tblPepsOrigen"]
        G --> H["Mostrar Notificación MSG-MAS-SUC-076"]
    end

    subgraph Paso3 ["Paso 3: Filtrado y Derivaciones"]
        G --> I{"❓ ¿Filtro por Origen o Situación?"}
        I -- "Sí" --> J["Seleccionar Criterios y Clic en Filtrar"]
        J --> E
        I -- "No" --> K{"❓ ¿Derivación Operativa?"}
        K -- "Búsqueda Reactiva" --> L["Derivar a HU-MAS-077"]
        K -- "Parametrizar en Bolsa PEP" --> M["Derivar a HU-MAS-050"]
    end

    G --> N(["🔴 Fin: Inventario Consultado"])
```

---

## 6. Casos de Uso y Matriz de Interacciones

### 6.1 Matriz de Casos de Uso
| Caso de Uso | Disparador | Actores | Flujo Principal | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01: Consulta General de PEPs** | Acceso a la ruta `/presupuesto/pep-disponibles`. | Gestor Integratel / Analista GETEC | Carga inicial del inventario completo de PEPs origen. | Grilla con listado paginado y badges semánticos. |
| **CU-02: Filtro por Situación Liberada** | Selección de `LIBERADO` y clic en "Filtrar". | Gestor Integratel / Analista GETEC | Consulta filtrada de elementos en situación activa. | Grilla con elementos aptos para bolsas presupuestales. |
| **CU-03: Filtro por Origen Presupuestal** | Selección de un origen específico (ej. `REGIONAL`). | Gestor Integratel / Analista GETEC | Segmentación de la fuente de financiamiento. | Grilla acotada a la fuente seleccionada. |
| **CU-04: Búsqueda Sin Coincidencias** | Filtro sin registros asociados en base de datos. | Gestor Integratel / Analista GETEC | Procesamiento de consulta vacía. | Mensaje `MSG-MAS-ERR-076` y grilla sin filas. |
| **CU-05: Expiración de Sesión** | Consulta con token vencido. | Gestor Integratel / Analista GETEC | Intercepción de seguridad y rechazo. | Redirección a login con mensaje `MSG-MAS-POR-001`. |

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-MAS-076 @smoke @happy_path
Escenario: Consulta general exitosa del inventario de PEPs origen SAP
  Dado que el usuario con rol "ROLE_GESTOR_INTEGRATEL" y permisos de lectura está autenticado
  Cuando accede a la ruta "/presupuesto/pep-disponibles"
  Entonces el sistema valida satisfactoriamente sus credenciales de acceso
  Y despliega la tabla "tblPepsOrigen" con el inventario de elementos PEP disponibles
  Y presenta las columnas NRO, ORIGEN, PEP 1, MONTO INICIAL, MONTO TEMPORAL y SITUACIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-076" con el total de registros encontrados

@HU-MAS-076 @happy_path @filtering
Escenario: Filtrado de elementos PEP por situación operativa liberada
  Dado que el usuario se encuentra en la consola de PEPs disponibles
  Cuando selecciona la opción "LIBERADO" en "cboFiltroSituacionPep" y presiona "btnFiltrarPepOrigen"
  Entonces el sistema procesa la búsqueda con dicho criterio
  Y actualiza la grilla mostrando únicamente los elementos PEP cuyo estado de situación sea LIBERADO
  Y resalta en color verde el badge de situación correspondiente

@HU-MAS-076 @negative @security
Escenario: Bloqueo de acceso a usuario con sesión expirada
  Dado que la sesión de usuario ha caducado
  Cuando intenta consultar la información en la consola de PEPs disponibles
  Entonces el sistema bloquea la operación respondiendo HTTP 401 Unauthorized
  Y redirige hacia la pantalla de autenticación mostrando el mensaje "MSG-MAS-POR-001"

@HU-MAS-076 @negative @error_backend
Escenario: Gestión de falla en servicio de sincronización WBS
  Dado que ocurre una indisponibilidad temporal en el servidor
  Cuando el usuario intenta consultar los PEPs disponibles
  Entonces el sistema intercepta la excepción respondiendo HTTP 500 Internal Server Error
  Y despliega la alerta oficial en pantalla "MSG-MAS-POR-002"

@HU-MAS-076 @alternative @empty
Escenario: Búsqueda sin registros coincidentes en el inventario PEP
  Dado que el analista selecciona una combinación de filtros sin elementos registrados
  Cuando presiona el botón "btnFiltrarPepOrigen"
  Entonces la grilla se visualiza vacía y se muestra la notificación informativa "MSG-MAS-ERR-076"
```

---

## 8. Matriz de Trazabilidad y Dependencias

| Elemento Origen | Identificador | Relación Funcional | Impacto |
| :--- | :--- | :--- | :--- |
| **Épica Padre** | `HL-134` | Marco institucional de mantenimiento presupuestal. | Agrupación estratégica. |
| **Historia Hermana** | `HU-MAS-077` | Búsqueda Reactiva y Verificación de Disponibilidad Operativa de PEPs. | Provee el mecanismo de búsqueda instantánea por código. |
| **Proceso Sucesor** | `HU-MAS-050` | Creación y Registro de Bolsas PEP. | Consume los PEPs liberados para conformar bolsas de inversión. |
| **Regla de Negocio** | `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP. | Exige que el PEP esté liberado y con saldo mayor a cero. |

---

## 9. Supuestos de Negocio y Precondiciones

1. **Sincronización Previa:** Los elementos PEP 1 deben haber sido sincronizados desde SAP ERP mediante las interfaces de réplica periódica hacia la base de datos de Más Despliegue.
2. **Moneda Base:** Todas las cifras monetarias se exhiben en Soles (PEN) con dos decimales de precisión.
3. **Rol Operativo:** La visualización está habilitada tanto para gestores de despliegue como para analistas financieros.

---

## 10. Criterios de Calidad y Definición de Terminado (DoD Funcional)

* [x] Redacción 100% funcional sin código SQL, DDL, entidades JPA ni detalles técnicos de bajo nivel.
* [x] Nombres de controles estandarizados bajo prefijos Java/.NET (`pnl`, `cbo`, `btn`, `tbl`, `lbl`, `bdg`, `spn`, `tst`).
* [x] Escenarios BDD Gherkin que contemplan casos de éxito, filtrado por situación, sesiones expiradas y fallas de backend.
* [x] Trazabilidad con la historia sucesora de búsqueda reactiva `HU-MAS-077`.
* [x] Aislamiento del dominio Más Despliegue (`mas_despliegue`) sin mezcla con otros dominios.

