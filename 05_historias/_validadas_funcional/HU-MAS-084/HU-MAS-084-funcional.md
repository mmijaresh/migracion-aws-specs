# Especificación Funcional: HU-MAS-084

## Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-084`
* **Título:** Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Presupuesto y Finanzas
* **Bounded Context:** Presupuesto
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-PRE-DESP-HUB` (`02_contexto/flujos/mas_despliegue/administrativo/presupuesto_mas_despliegue.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 6.00 Story Points (18.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
La gestión presupuestaria integral del dominio Más Despliegue abarca una estructura financiera dual y altamente especializada, compuesta por:
1. **Pilar A - Estructura Financiera CAPEX (Inversión SAP PS):** Administra las fuentes de financiamiento de capital mediante Bolsas presupuestales vinculadas a elementos PEP (WBS) y grafos de operación SAP, controlando techos financieros, márgenes de tolerancia y disponibilidad operativa para obras de despliegue móvil y fijo.
2. **Pilar B - Arquitectura Presupuestal OPEX (Gasto Operativo):** Custodia las partidas operativas corrientes a través de líneas base, combinatorias contables, fases de ejecución, configuración por subproyecto y cuotas asignadas a empresas colaboradoras (contratas).
3. **Pilar C - Catálogos de ID Producto y Cuentas:** Parametriza los identificadores unificados de producto que enlazan las órdenes de compra con las cuentas contables de gasto y proyectos de inversión.

Debido a la diversidad de roles y a la complejidad de las operaciones financieras, se requiere una **Consola Hub Centralizada** que actúe como portal de entrada unificado y enrutador inteligente. Esta consola ofrece una vista organizada en cuadrícula responsiva, indicadores ejecutivos en tiempo real, búsqueda reactiva de herramientas y habilitación dinámica de accesos según el perfilamiento formal de cada usuario, evitando la dispersión de rutas y garantizando que solo el personal facultado acceda a cada submódulo financiero.

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas):** Usuario principal responsable de monitorear techos presupuestales, configurar líneas y cuotas de contratación.
* **Supervisor de Finanzas:** Supervisa la coherencia global entre CAPEX y OPEX, y audita las bolsas de inversión.
* **Gestor Integratel / Gestor Móvil:** Consulta disponibilidad presupuestal para imputación de obras en curso.
* **Administrador del Sistema:** Administra la asignación de permisos y supervisa la disponibilidad de los servicios del portal.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Vista portal interactiva dividida en los 3 pilares financieros (CAPEX, OPEX e ID Producto).
  * Tarjetas de despacho para los 10 submódulos presupuestales especializados con títulos, descripciones y badges de acceso.
  * Barra de búsqueda reactiva en cliente para filtrado dinámico de submódulos por palabras clave.
  * Panel de indicadores ejecutivos con contadores de bolsas activas, líneas OPEX configuradas e IDs de producto.
  * Evaluación contextual de privilegios de usuario para mostrar accesos habilitados o restringidos.
  * Navegación asistida con preservación de historial y migas de pan institucionales.
* **Fuera del Alcance:**
  * Modificación o edición directa de datos financieros dentro del propio Hub (se realiza en las consolas de cada submódulo).
  * Emisión de solicitudes u órdenes de compra (atendido en las bandejas operativas correspondientes).
  * Liquidación contable o interfaces directas hacia SAP ERP.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador accede a ruta /presupuesto/hub"]) --> ValidaPermisoPadre{"¿Posee permiso padre de Presupuesto?"}
    
    ValidaPermisoPadre -- "No" --> DenegarAcceso["Bloqueo HTTP 403 y alerta MSG-MAS-PRE-002"]
    DenegarAcceso --> RedirigirHome["Redirección a pantalla de inicio"]
    
    ValidaPermisoPadre -- "Sí" --> CargarPortal["Consulta opciones del Hub y métricas de alto nivel"]
    CargarPortal --> RenderGrid["Renderiza pnlHubPresupuesto con los 3 pilares financieros"]
    
    RenderGrid --> AccionUsuario{"¿Qué acción realiza el operador?"}
    
    AccionUsuario -- "Filtrar por texto" --> EscribirBusqueda["Ingresa texto en txtBusquedaRapidaHub"]
    EscribirBusqueda --> FiltrarTarjetas{"¿Existen coincidencias?"}
    FiltrarTarjetas -- "Sí" --> MostrarCoincidentes["Mantiene visibles solo las tarjetas que coinciden"]
    FiltrarTarjetas -- "No" --> AlertaNoResultados["Muestra aviso MSG-MAS-ERR-084"]
    
    AccionUsuario -- "Seleccionar Submódulo" --> ClickTarjeta["Operador pulsa tarjeta de submódulo"]
    ClickTarjeta --> ValidaPermisoHijo{"¿Usuario posee permiso específico del submódulo?"}
    
    ValidaPermisoHijo -- "No" --> TarjetaInactiva["Tarjeta bloqueada o aviso de restricción específica"]
    ValidaPermisoHijo -- "Sí" --> EnrutarSubmodulo["Navegación reactiva hacia la ruta del submódulo"]
    
    EnrutarSubmodulo --> ActualizarMigas["Actualiza migas de pan y carga interfaz del submódulo"]
    ActualizarMigas --> Fin(["🔴 Fin del Proceso de Enrutamiento"])
```

### 3.1 Descripción de Etapas del Proceso
1. **Acceso y Autenticación:** El operador accede a la ruta `/presupuesto/hub`. El sistema verifica que la sesión esté activa y que el usuario cuente con el permiso de acceso general al módulo de Presupuesto + Despliegues.
2. **Carga y Renderizado de Pilares:** La consola consulta las opciones disponibles y las métricas analíticas, desplegando los 3 pilares:
   * **Pilar A (CAPEX):** Bolsas PEP, Margen PEP, PEP Disponibles y Matriz Subproyecto-PEP-Grafo.
   * **Pilar B (OPEX):** Línea Base, Combinatoria Contable, Línea por Fase/Transferencias, Conf. Subproyecto y Línea Proveedor.
   * **Pilar C (ID Producto):** Mantenimiento de ID Producto.
3. **Búsqueda Reactiva en Tiempo Real:** El operador puede ingresar términos como *"margen"*, *"proveedor"*, *"bolsa"* o *"combinatoria"*, reduciendo al instante las tarjetas mostradas en la pantalla.
4. **Despacho y Enrutamiento Seguro:** Al hacer clic sobre cualquier tarjeta habilitada, el sistema valida el permiso específico del submódulo y transfiere al usuario a la ruta correspondiente, preservando el contexto y la trazabilidad de navegación (`RN-GLO-001`).

---

## 4. Matriz de Componentes UI y Controles Funcionales

Todos los identificadores de controles se apegan a la convención canónica de interfaces (`pnl`, `lbl`, `txt`, `btn`, `tst`).

| Identificador Control | Tipo de Elemento | Obligatorio | Estado Inicial | Comportamiento y Validación Funcional |
|---|---|:---:|:---:|---|
| `pnlHubPresupuesto` | Panel Contenedor | Sí | Visible | Contenedor principal de cuadrícula modular para los 3 pilares financieros. |
| `lblTituloHub` | Etiqueta de Encabezado | Sí | Visible | Título institucional de la consola y descripción del alcance financiero. |
| `txtBusquedaRapidaHub` | Cuadro de Búsqueda | No | Vacío | Filtrado reactivo en memoria que evalúa títulos y etiquetas de las tarjetas en cada pulsación. |
| `pnlResumenMetricasPresupuesto` | Panel de Métricas | No | Visible | Contenedores con cifras consolidadas: Bolsas PEP activas, Líneas OPEX e IDs de producto. |
| `pnlPilarCapex` | Tarjeta de Pilar A | Sí | Visible | Sección contenedora de las 4 opciones de inversión CAPEX. |
| `btnNavBolsaPep` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/bolsa-pep`. Habilitado con permiso de Bolsas PEP. |
| `btnNavMargenPep` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/margen-pep`. Habilitado con permiso de Margen PEP. |
| `btnNavPepDisponibles` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/pep-disponibles`. Habilitado con permiso de PEP Disponibles. |
| `btnNavSubproyectoPepGrafo`| Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/subproyecto-pep-grafo`. Habilitado con permiso de Matriz PEP/Grafo. |
| `pnlPilarOpex` | Tarjeta de Pilar B | Sí | Visible | Sección contenedora de las 5 opciones de gasto operativo OPEX. |
| `btnNavLineaOpexBase` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/linea-opex`. Habilitado con permiso de Línea Base. |
| `btnNavCombinatoriaOpex` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/linea-opex-combinatoria`. Habilitado con permiso de Combinatoria. |
| `btnNavLineaOpexFase` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/linea-opex-fase`. Habilitado con permiso de Línea por Fase. |
| `btnNavLineaOpexSubproyecto`| Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/linea-opex-fase-subproyecto`. Habilitado con permiso de Conf. Subproyecto. |
| `btnNavLineaOpexProveedor` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/linea-opex-proveedor`. Habilitado con permiso de Línea Proveedor. |
| `pnlPilarIdProducto` | Tarjeta de Pilar C | Sí | Visible | Sección contenedora de la parametrización de cuentas e IDs. |
| `btnNavMantIdProducto` | Tarjeta / Botón Enlace | Sí | Condicional | Navega a `/presupuesto/mant-id-producto`. Habilitado con permiso de ID Producto. |
| `tstNotificacionHub` | Notificación Flotante | No | Oculto | Mensaje temporal ante restricciones de navegación o alertas operativas. |

---

## 5. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica y Validación Funcional | Impacto Operativo |
|---|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Hub estructura y segrega de manera visible e infranqueable los submódulos de inversión CAPEX de los de gasto operativo OPEX. | Evita cruces conceptuales y operativos entre cuentas de capital y gasto corriente. |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Estructuras WBS | Custodia el acceso formal hacia los submódulos de asignación y balance de bolsas financieras. | Integridad de fondos y techos presupuestarios aprobados. |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento Presupuestal | Informa en el resumen de métricas ejecutivas la condición de vigencia de las bolsas y líneas activas. | Alerta temprana ante partidas presupuestales próximas a caducar. |
| `RN-MAS-017` | Mapeo Estructural Subproyecto, PEP y Grafo | Canaliza la navegación hacia el mantenimiento de enlaces estructurales para obras móviles. | Coherencia en la imputación contable downstream. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal OPEX y Contrato Marco | Conecta hacia las consolas de custodia de techos y cuotas por proveedor habilitadas para compras. | Gobernanza en contrataciones y adjudicaciones operativas. |
| `RN-GLO-001` | Auditoría Inmutable y Telemetría de Navegación | Los accesos al Hub y el despacho hacia submódulos registran eventos de trazabilidad y analítica de uso. | Auditoría y control de actividad por usuario corporativo. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión formal del privilegio general de acceso al módulo de presupuesto. | Seguridad y control de acceso centralizado. |

---

## 6. Catálogo de Mensajes del Sistema (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Desencadenante / Acción Requerida |
|---|:---:|---|---|
| `MSG-MAS-PRE-001` | Error / Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Pérdida de vigencia del token de seguridad del usuario. |
| `MSG-MAS-PRE-002` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para el módulo Presupuesto + Despliegues."` | Acceso denegado al portal Hub por carencia de permiso general. |
| `MSG-MAS-PRE-003` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."` | Intento de navegación no autorizado hacia Bolsas PEP. |
| `MSG-MAS-PRE-004` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."` | Intento de navegación no autorizado hacia Margen PEP. |
| `MSG-MAS-PRE-005` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX."` | Intento de navegación no autorizado hacia Líneas OPEX Base. |
| `MSG-MAS-PRE-006` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX por Proveedor."` | Intento de navegación no autorizado hacia Líneas por Proveedor. |
| `MSG-MAS-PRE-007` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."` | Intento de navegación no autorizado hacia ID Producto. |
| `MSG-MAS-ERR-084` | Advertencia / UI | `"No se encontraron submódulos presupuestales que coincidan con el criterio ingresado."` | Búsqueda reactiva sin coincidencias entre las tarjetas del Hub. |

---

## 7. Casos de Uso y Escenarios de Prueba Gherkin (BDD Exhaustivos)

```gherkin
@HU-MAS-084 @smoke @happy_path
Escenario: Acceso general exitoso a la Consola Hub de Presupuesto + Despliegues
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y privilegio general de presupuesto está autenticado
  Cuando accede a la ruta "/presupuesto/hub"
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la consola "pnlHubPresupuesto" mostrando los 3 pilares financieros
  Y presenta las tarjetas de acceso correspondientes al Pilar A (CAPEX), Pilar B (OPEX) y Pilar C (ID Producto)

@HU-MAS-084 @happy_path @navigation
Escenario: Despacho operativo y navegación hacia un submódulo específico
  Dado que el usuario visualiza las tarjetas del Pilar B en la consola Hub
  Cuando hace clic sobre el botón "btnNavLineaOpexProveedor"
  Entonces el sistema verifica la posesión del privilegio específico de Línea OPEX Proveedor
  Y navega de forma fluida hacia la ruta "/presupuesto/linea-opex-proveedor"
  Y actualiza las migas de pan reflejando el nuevo contexto operativo

@HU-MAS-084 @happy_path @quick_search
Escenario: Búsqueda rápida reactiva de submódulos en el Hub
  Dado que la consola Hub muestra la totalidad de las 10 tarjetas presupuestales
  Cuando el usuario ingresa el texto "Margen" en "txtBusquedaRapidaHub"
  Entonces la cuadrícula filtra instantáneamente los elementos
  Y mantiene visible únicamente la tarjeta "btnNavMargenPep"
  Y oculta las tarjetas que no contengan dicho criterio

@HU-MAS-084 @negative @quick_search_no_results
Escenario: Búsqueda reactiva sin coincidencias en tarjetas
  Dado que el operador ingresa un término inexistente "CuentasPorPagar" en "txtBusquedaRapidaHub"
  Cuando se evalúa el filtro reactivo
  Entonces todas las tarjetas se ocultan temporalmente
  Y se despliega el mensaje de aviso "MSG-MAS-ERR-084"

@HU-MAS-084 @negative @security @parent_rbac
Escenario: Bloqueo de acceso general por carencia del privilegio general de presupuesto
  Dado que un usuario autenticado carece del permiso general para el módulo de presupuesto
  Cuando intenta navegar directamente hacia la URL "/presupuesto/hub"
  Entonces el sistema bloquea el enrutamiento con error de acceso denegado
  Y despliega la alerta "MSG-MAS-PRE-002"
  Y redirige la sesión hacia la página de inicio
```

---

## 8. Interacciones con Otros Módulos y Dependencias

* **Punto de Enrutamiento Raíz:** La consola Hub es el nodo matriz que despacha la navegación hacia los 10 submódulos de la suite de presupuesto:
  * **Pilar A (CAPEX):** `HU-MAS-049`..`052` (Bolsas PEP), `HU-MAS-073`..`075` (Margen PEP), `HU-MAS-076`..`077` (PEP Disponibles), `HU-MAS-078`..`079` (Matriz Subproyecto-PEP-Grafo).
  * **Pilar B (OPEX):** `HU-MAS-069`..`070` (Línea Base), `HU-MAS-058`..`060` (Combinatoria), `HU-MAS-065`..`068` (Línea por Fase), `HU-MAS-061`..`064` (Conf. Subproyecto), `HU-MAS-080`..`083` (Línea Proveedor).
  * **Pilar C (ID Producto):** `HU-MAS-071`..`072` (Mantenimiento ID Producto).
* **Dependencias de Autenticación:** Se apoya en el servicio corporativo de control de accesos para obtener los roles y privilegios funcionales asignados a la sesión del usuario (`RN-GLO-002`).

---

## 9. Validaciones de Datos y Tratamiento de Errores

| Escenario de Error | Condición Disparadora | Comportamiento del Sistema | Mensaje Mostrado |
|---|---|---|---|
| Carencia de permiso padre | Intento de acceso a `/presupuesto/hub` sin privilegio general. | Bloqueo inmediato de ruta con redirección a página de inicio. | `MSG-MAS-PRE-002` |
| Carencia de permiso en tarjeta | Clic en tarjeta de submódulo para el cual el usuario no tiene autorización. | Tarjeta visualmente restringida o emisión de alerta bloqueante. | `MSG-MAS-PRE-003` a `007` |
| Búsqueda sin coincidencias | Ingreso de cadena de texto que no coincide con títulos ni descripciones. | Ocultación transitoria de tarjetas con mensaje explicativo. | `MSG-MAS-ERR-084` |
| Expiración de credenciales | Caducidad del token durante la navegación en la consola. | Bloqueo de interacción y redirección a login corporativo. | `MSG-MAS-PRE-001` |

---

## 10. Glosario de Términos de Negocio

* **Consola Hub (Enrutador Central):** Consola principal que agrupa, categoriza y gobierna los accesos hacia múltiples submódulos de un mismo dominio funcional.
* **Pilar CAPEX (Capital Expenditure):** Conjunto de herramientas dedicadas a la gestión de inversiones en activos fijos, infraestructura y despliegue de redes mediante proyectos SAP.
* **Pilar OPEX (Operational Expenditure):** Conjunto de herramientas enfocadas en la administración de gastos operativos corrientes, mantenimiento y contratos de soporte.
* **Pilar ID Producto:** Módulo transversal que estandariza la codificación unificada de productos, vinculándolos con cuentas contables y bolsas de financiamiento.
* **Bento-Grid:** Patrón de diseño de interfaz que distribuye componentes en tarjetas responsivas de tamaños proporcionados, facilitando el escaneo visual rápido.

