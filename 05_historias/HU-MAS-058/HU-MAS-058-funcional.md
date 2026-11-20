# Historia de Usuario HU-MAS-058: Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-058` |
| **Título** | Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Combinatorias Contables |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Gestión Contable OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Gestor Móvil Telefónica, Gestor Integratel |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-COMBINATORIA` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md`) |
| **Complejidad / Estimación** | Media / **6.00 Story Points** (20 horas ideales) |
| **Estado** | `Validado Funcional` |
| **Historial de Versiones** | 1.0.0 (Migración Cloud Nativa Spring Boot 3 / AWS Aurora PostgreSQL) |

### 1.1. Contexto de Negocio
En el marco de la gestión presupuestaria de Más Despliegue, las inversiones de capital (CAPEX) se canalizan a través de proyectos y bolsas PEP. Sin embargo, los requerimientos de gasto operativo (**OPEX**) —tales como servicios recurrentes de mantenimiento, adecuaciones menores en campo, soporte operativo SBE y cuadrillas técnicas— demandan una estructura contable distinta para su correcta imputación financiera en SAP ERP.

Para que una orden de compra o requerimiento OPEX pueda emitirse sin ser rechazado por las validaciones automáticas de SAP FI/CO, debe estar imputado a una **Combinatoria Contable** previamente autorizada y validada. Dicha combinatoria está conformada por una terna indisoluble: el **Centro de Costos (CECO)**, la **Cuenta Contable** de gasto y el **Área Funcional**.

La presente historia de usuario proporciona la consola de consulta y auditoría que permite a los analistas financieros de GETEC y a los gestores de despliegue visualizar, buscar y fiscalizar el catálogo de combinatorias contables OPEX disponibles, sirviendo como catálogo maestro para la parametrización de líneas presupuestarias y contratos marco.

---

## 2. Descripción de la Historia de Usuario

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX responsable del control de gasto en Más Despliegue,
QUIERO:  Consultar, buscar y visualizar en una grilla interactiva paginada la totalidad de combinatorias contables activas (CECO, Cuenta Contable y Área Funcional),
PARA:    Auditar que los subproyectos y contratos marco de gasto operativo dispongan de ternas contables homologadas ante SAP FI/CO, evitando rechazos en la emisión de órdenes de compra y garantizando la consistencia presupuestal.
```

### 2.2. Criterios Generales de Éxito
- **Consulta Integral y Paginada:** Visualización fluida del catálogo de combinatorias con soporte de paginación (10, 25, 50, 100 registros) y ordenamiento cronológico por fecha de registro descendente.
- **Búsqueda Parametrizada y Multicriterio:** Filtros rápidos reactivos por código de Centro de Costos (`CECO`), código de `Cuenta Contable` y código de `Área Funcional` con coincidencia parcial insensible a mayúsculas/minúsculas.
- **Identificación Clara de Vigencia:** Resaltado semántico mediante badges de estado (`ACTIVO` / `INACTIVO`).
- **Trazabilidad de Autoría (`RN-GLO-001`):** Despliegue inalterable del usuario responsable del alta y el timestamp exacto de registro en base de datos.
- **Acceso Restringido por Perfiles (`RN-GLO-002`):** Protección de la vista y los servicios de backend mediante permisos RBAC y scope de lectura.
- **Navegación Fluida hacia Mantenimientos:** Botones directos para invocar el diálogo de alta unitaria interactiva (`HU-MAS-059`) y el modal de importación masiva vía Excel (`HU-MAS-060`).

---

## 3. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Descripción y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La combinatoria contable aplica exclusivamente a la modalidad de gasto operativo (OPEX). Cada registro representa una terna contable estructurada (`CECO`, `Cuenta`, `Área Funcional`) requerida para imputaciones contables en SAP FI/CO. |
| **RN-MAS-022** | Validación Presupuestal OPEX y Asignación de Línea | Ninguna obra o subproyecto de gasto operativo puede emitir solicitudes de compra ni vincularse a una línea presupuestaria si carece de una combinatoria formalmente registrada y en estado `ACTIVO` en el catálogo maestro. |
| **RN-GLO-001** | Auditoría Inmutable | Todo registro visualizado en el catálogo refleja de forma inalterable el autor (`usuario_registro`), el timestamp de creación (`fecha_registro`) y el estado de vigencia actual para propósitos de fiscalización contable. |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:presupuesto:combinatoria_opex:read` emitido por el sistema central de autenticación corporativo. |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Combinatorias OPEX"]) --> ValidaPermisos{"¿Usuario autenticado<br>y con scope de lectura?"}
    ValidaPermisos -- No --> DeniegaAcceso["Mostrar MSG-MAS-SEC-002 / HTTP 403 Forbidden"]
    DeniegaAcceso --> FinError(["🔴 Acceso Bloqueado"])

    ValidaPermisos -- Sí --> CargaInicial["Invocación GET /presupuesto/combinatorias-opex (Página 1, Size=25)"]
    CargaInicial --> MuestraGrilla["Renderizar Grilla tblCombinatoriasOpex:<br>NRO | CECO | CUENTA | ÁREA FUNCIONAL | ESTADO | USUARIO | FECHA"]
    MuestraGrilla --> MuestraToast["Desplegar MSG-MAS-SUC-058 con total de registros"]

    MuestraGrilla --> Interaccion{"Acción del Usuario"}
    
    Interaccion -- Filtrar por CECO / Cuenta / Área --> AplicaFiltros["Gestor ingresa criterios en inputs y presiona 'Filtrar'"]
    AplicaFiltros --> ConsultaFiltrada["GET con query params ceco, cuenta, areaFuncional"]
    ConsultaFiltrada --> HayResultados{"¿Existen registros?"}
    HayResultados -- Sí --> MuestraGrilla
    HayResultados -- No --> MuestraVacio["Desplegar estado vacío con MSG-MAS-ERR-058"]
    MuestraVacio --> Interaccion

    Interaccion -- Limpiar Filtros --> ResetFiltros["Limpiar inputs y restablecer consulta inicial"]
    ResetFiltros --> CargaInicial

    Interaccion -- Clic en 'Nueva Combinatoria' --> AbreAlta["Abrir Modal de Alta Unitaria (HU-MAS-059)"]
    Interaccion -- Clic en 'Carga Masiva' --> AbreCarga["Abrir Modal de Importación Batch Excel (HU-MAS-060)"]
```

---

## 5. Especificación de la Interfaz de Usuario (UI/UX Funcional)

### 5.1. Estructura y Navegación
- **Ruta de Acceso en Menú:** `Gestión Administrativa` $\rightarrow$ `Presupuesto OPEX` $\rightarrow$ `Combinatorias Contables`.
- **Ruta del Frontend:** `/presupuesto/linea-opex/combinatorias`.

### 5.2. Componentes de la Pantalla

#### A. Barra de Navegación y Herramientas Superiores
- **Breadcrumb:** `Inicio` > `Presupuesto` > `Combinatorias OPEX`.
- **Título de la Vista:** *"Catálogo de Combinatorias Contables OPEX"*.
- **Subtítulo:** *"Parametrización y consulta de ternas contables (CECO, Cuenta y Área Funcional) para la imputación de gasto operativo en Más Despliegue"*.
- **Botón `btnAbrirModalRegistro` ("+ Nueva Combinatoria"):**
  - Acción: Abre el modal `#modalAddCombinatoria` para el registro individual asistido (`HU-MAS-059`).
  - Visibilidad: Condicionada a roles con privilegios de escritura (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
- **Botón `btnAbrirModalImportacion` ("Carga Masiva Excel"):**
  - Acción: Abre el modal `#modalImportComb` para la subida batch vía archivo Excel (`HU-MAS-060`).

#### B. Panel de Filtros de Búsqueda (`pnlFiltrosCombinatoriaOpex`)
Tarjeta superior que agrupa los controles de filtrado dinámico:
- **`txtFiltroCeco` (Input de Texto):** Filtro por código de Centro de Costos (ej. `PEN100200`). Soporta coincidencia parcial.
- **`txtFiltroCuenta` (Input de Texto):** Filtro por número de Cuenta Contable (ej. `63111001`).
- **`txtFiltroAreaFuncional` (Input de Texto):** Filtro por código de Área Funcional (ej. `AF01`).
- **`btnFiltrarCombinatorias` (Botón Principal):** Dispara la consulta al backend con los criterios ingresados y activa el indicador de carga (`spnCargandoCombinatorias`).
- **`btnLimpiarFiltros` (Botón Secundario):** Limpia el contenido de los inputs y recarga la vista completa con los valores predeterminados.

#### C. Grilla de Datos Principal (`tblCombinatoriasOpex`)
Tabla interactiva con paginación configurable (10, 25, 50 o 100 elementos por página) y ordenamiento reactivo por columnas:
1. `NRO`: Índice numérico correlativo de la página actual.
2. `CECO`: Código del Centro de Costos resaltado en tipografía monoespaciada para evitar confusiones de caracteres.
3. `CUENTA`: Código numérico de la Cuenta Contable de gasto.
4. `ÁREA FUNCIONAL`: Código corporativo del Área Funcional de imputación.
5. `ESTADO`: Badge visual con código semántico:
   - `🟢 ACTIVO`: Habilitada para asignación a contratos y órdenes.
   - `⚪ INACTIVO`: Deshabilitada por obsolescencia o baja contable.
6. `USUARIO REG.`: Identificador o username del operador que dio de alta la combinatoria (`usuario_registro`).
7. `FECHA REG.`: Marca de tiempo en formato `YYYY-MM-DD HH:mm:ss` en huso horario local (`America/Lima`).

#### D. Estado Vacío y Mensajería de Feedback
- Si la búsqueda no arroja coincidencias, se despliega una ilustración con el texto oficial `MSG-MAS-ERR-058` (*"No se encontraron combinatorias contables para los criterios de búsqueda especificados"*).
- Al completar la carga de datos, se despliega una notificación toast informativa `MSG-MAS-SUC-058` indicando el volumen total de registros encontrados.

---

## 6. Catálogo de Mensajes Funcionales del Sistema

| Código de Mensaje | Tipo | Texto Oficial del Mensaje | Causa / Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-058` | Informativo | *Catálogo de combinatorias OPEX consultado exitosamente. Se encontraron {total} registros.* | Feedback emitido al completar la carga de datos en la grilla. |
| `MSG-MAS-CMB-001` | Error | *Su sesión ha expirado, ingrese nuevamente.* | Bloqueo por expiración de sesión o token JWT inválido (HTTP 401). |
| `MSG-MAS-ERR-058` | Advertencia | *No se encontraron combinatorias contables para los criterios de búsqueda especificados.* | Notificación en pantalla cuando una búsqueda filtrada no arroja resultados. |
| `MSG-MAS-SEC-002` | Error | *Acceso denegado: no cuenta con privilegios para consultar combinatorias contables OPEX.* | Bloqueo por ausencia de permisos o scope de lectura (HTTP 403). |

---

## 7. Escenarios de Aceptación BDD (Cucumber / Gherkin)

### Escenario 1: Consulta general exitosa del catálogo de combinatorias (Camino Feliz)
```gherkin
Característica: Consulta y visualización del catálogo de combinatorias contables OPEX
  Como Analista GETEC
  Quiero consultar el inventario de combinatorias contables OPEX
  Para auditar las ternas autorizadas de imputación presupuestal

  Escenario: Carga inicial exitosa del catálogo paginado
    Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:read" está autenticado
    Cuando accede a la ruta "/presupuesto/linea-opex/combinatorias"
    Entonces el sistema valida satisfactoriamente los privilegios RBAC
    Y despliega la grilla "tblCombinatoriasOpex" con las combinatorias contables registradas
    Y muestra las columnas NRO, CECO, CUENTA, ÁREA FUNCIONAL, ESTADO, USUARIO REG. y FECHA REG.
    Y emite la notificación oficial "MSG-MAS-SUC-058" con el recuento total de registros encontrados
```

### Escenario 2: Filtrado específico de combinatorias por Centro de Costos
```gherkin
  Escenario: Búsqueda reactiva por Centro de Costos
    Dado que el usuario se encuentra en la consola de combinatorias contables
    Cuando ingresa "PEN100200" en el campo "txtFiltroCeco" y hace clic en "btnFiltrarCombinatorias"
    Entonces el sistema envía la solicitud con el parámetro de búsqueda
    Y actualiza la grilla mostrando exclusivamente las combinatorias cuyo CECO coincide con el criterio ingresado
    Y mantiene la coherencia de la paginación según los resultados obtenidos
```

### Escenario 3: Búsqueda sin coincidencias en el catálogo
```gherkin
  Escenario: Búsqueda filtrada que arroja cero resultados
    Dado que el usuario ingresa un criterio inexistente "99999999" en "txtFiltroCuenta"
    Cuando hace clic en "btnFiltrarCombinatorias"
    Entonces la grilla se visualiza en estado vacío
    Y muestra el mensaje informativo "MSG-MAS-ERR-058: No se encontraron combinatorias contables para los criterios de búsqueda especificados"
```

### Escenario 4: Bloqueo de acceso por sesión expirada
```gherkin
  Escenario: Acceso con token JWT expirado
    Dado que la sesión del usuario ha expirado
    Cuando intenta consultar la consola de combinatorias OPEX
    Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
    Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-CMB-001: Su sesión ha expirado, ingrese nuevamente"
```

### Escenario 5: Restablecimiento de filtros de búsqueda
```gherkin
  Escenario: Limpieza de filtros y recarga del catálogo completo
    Dado que el usuario aplicó filtros de búsqueda en "txtFiltroCeco" y "txtFiltroCuenta"
    Cuando hace clic en el botón "btnLimpiarFiltros"
    Entonces el sistema limpia el contenido de todos los campos de búsqueda
    Y recarga automáticamente la grilla con el listado completo de combinatorias activas
```

---

## 8. Matriz de Trazabilidad de Requerimientos (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-058-01** | Consulta general de combinatorias con paginación | RN-MAS-010 | Retorna HTTP 200 con listado paginado y orden descendente por fecha | Crítica |
| **TC-MAS-058-02** | Filtrado por coincidencia parcial en CECO | Usabilidad | Filtra la grilla mostrando exclusivamente los registros con coincidencia en CECO | Alta |
| **TC-MAS-058-03** | Filtrado por Cuenta Contable | Usabilidad | Filtra la grilla por código exacto o parcial de cuenta contable | Alta |
| **TC-MAS-058-04** | Filtrado por Área Funcional | Usabilidad | Filtra la grilla por código de área funcional | Alta |
| **TC-MAS-058-05** | Búsqueda sin coincidencias | UI/UX | Visualiza estado vacío con notificación `MSG-MAS-ERR-058` | Media |
| **TC-MAS-058-06** | Acceso sin token JWT o sesión caducada | RN-GLO-002 | Intercepción con HTTP 401 y redirección a login con `MSG-MAS-CMB-001` | Crítica |
| **TC-MAS-058-07** | Acceso con token carente del scope requerido | RN-GLO-002 | Retorna HTTP 403 Forbidden con `MSG-MAS-SEC-002` | Crítica |
| **TC-MAS-058-08** | Inmutabilidad y transparencia de autoría y fecha | RN-GLO-001 | Despliega `usuario_registro` y `fecha_registro` inalterables | Alta |
| **TC-MAS-058-09** | Acción de limpieza de filtros | Usabilidad | Blanqueo de inputs y recarga completa de registros activos | Menor |

---

## 9. Consideraciones Operativas y Supuestos de Negocio

### 9.1. Supuestos Operativos
1. **Volumetría del Catálogo:** El catálogo de combinatorias contables OPEX en Más Despliegue oscila típicamente entre 50 y 300 registros activos, lo que garantiza tiempos de respuesta inferiores a 200 ms por consulta paginada.
2. **Homologación con SAP FI/CO:** Toda combinatoria registrada en el catálogo debe corresponder a un CECO, Cuenta y Área Funcional creados previamente en el maestro de finanzas de SAP.
3. **No Eliminación Física:** Las combinatorias no se eliminan físicamente de la base de datos; ante bajas contables, se procede a la inactivación lógica (`estado = 0`), preservando la integridad referencial con órdenes históricas.

### 9.2. Dependencias con Otras Historias
- **Sucesoras:**
  - `HU-MAS-059`: Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad (modal de alta asistida).
  - `HU-MAS-060`: Carga e Importación Masiva de Combinatorias Contables OPEX vía Archivo Excel.
  - `HU-MAS-061`: Bandeja de Mantenimiento de Líneas Presupuestarias OPEX (donde se vinculan las combinatorias activas).

---

## 10. Glosario Funcional Específico

- **Centro de Costos (CECO):** Unidad organizativa dentro de una sociedad en SAP que representa una ubicación delimitada donde se originan costos operativos.
- **Cuenta Contable:** Código numérico normalizado del plan de cuentas de SAP FI que clasifica la naturaleza económica del gasto (ej. servicios de instalación, arrendamiento, transporte).
- **Área Funcional:** Dimensión contable en SAP utilizada para estructurar las cuentas de pérdidas y ganancias según funciones operativas (ej. Operaciones de Red, Mantenimiento Preventivo).
- **Combinatoria Contable OPEX:** Terna relacional unívoca (`CECO` + `Cuenta` + `Área Funcional`) que define la imputación de gastos corrientes en las órdenes de compra.
- **Línea Presupuestaria OPEX:** Agrupación financiera anual o contractual que contiene el techo de gasto operativo asignado a un subproyecto móvil.

