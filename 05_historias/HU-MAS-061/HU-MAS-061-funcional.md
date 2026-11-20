# Historia de Usuario HU-MAS-061: Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-061` |
| **Título** | Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Configuración Subproyecto - Línea OPEX |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Finanzas OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Gestor Móvil Telefónica, Gestor Integratel |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`) |
| **Complejidad / Estimación** | Media / **6.00 Story Points** (20 horas ideales) |
| **Estado** | `Validado Funcional` |
| **Historial de Versiones** | 1.0.0 (Migración Cloud Nativa Spring Boot 3 / AWS Aurora PostgreSQL) |

### 1.1. Contexto de Negocio
En el modelo operativo de Más Despliegue, las obras de gasto corriente (**OPEX**) no se financian mediante proyectos de capital o bolsas PEP, sino que consumen bolsas presupuestarias operativas asignadas por año fiscal (**Fase**) y agrupadas en **Líneas OPEX** (por ejemplo, mantenimiento de accesos, soporte de infraestructura o adecuaciones SBE).

Para que un subproyecto técnico (ejemplo: Planta Interna o Despliegue Móvil) pueda generar requerimientos de contratación, cotizaciones y órdenes de compra en SAP, debe existir una vinculación formal y activa que asocie dicho Subproyecto con su respectiva Línea OPEX anualizada y su terna contable de imputación (**CECO**, **Cuenta Contable** y **Área Funcional**).

La presente historia de usuario proporciona la consola de control y visualización que permite a los analistas financieros de GETEC y gestores operativos consultar, filtrar, auditar y fiscalizar la matriz completa de asignaciones vigentes, sirviendo de base para la gobernanza presupuestaria de las compras operativas.

---

## 2. Descripción de la Historia de Usuario

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX responsable del control presupuestario,
QUIERO:  Consultar, filtrar por Subproyecto, Línea OPEX y Fase Anual, y visualizar en una grilla interactiva las relaciones activas entre los subproyectos técnicos y sus combinatorias de financiamiento de gasto operativo,
PARA:    Monitorear y auditar la correcta parametrización presupuestaria de las obras de Planta Interna y Despliegue Móvil, asegurando que cada subproyecto disponga de una línea de gasto corriente homologada ante SAP para autorizar compras y cotizaciones.
```

### 2.2. Criterios Generales de Éxito
- **Visualización Completa de la Matriz:** Despliegue en grilla de 7 columnas: Subproyecto, Línea OPEX, Fase Anual, Centro de Costos (CECO), Cuenta Contable, Área Funcional y Columna de Acción.
- **Filtrado Multicriterio Reactivo:** Filtros dinámicos superiores por Subproyecto (`cboFiltroSubproyecto`), Línea OPEX (`cboFiltroLineaOpex`) y Fase Anual (`cboFiltroFase`) con soporte de autocompletado y limpieza rápida.
- **Control de Acceso y Perfiles (`RN-GLO-002`):** Protección de la vista y servicios de backend mediante permisos RBAC y scope de lectura.
- **Trazabilidad de Autoría (`RN-GLO-001`):** Disponibilidad de la fecha y usuario de registro original para fines de fiscalización contable.
- **Hub de Navegación Operativa:** Acceso directo a las acciones de mantenimiento: asignación unitaria asistida (`HU-MAS-062`), importación masiva vía Excel (`HU-MAS-063`) y acción de desvinculación con confirmación modal (`HU-MAS-064`).

---

## 3. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Descripción y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda vinculación gobernada por este módulo aplica exclusivamente para obras de gasto operativo (OPEX), asociando subproyectos a ternas contables de gasto (`CECO`, `Cuenta`, `Área Funcional`). |
| **RN-MAS-022** | Validación Presupuestal OPEX y Asignación de Línea | La existencia de un enlace activo en esta matriz es condición mandatoria para autorizar la creación, cotización y emisión de órdenes de compra en obras OPEX. La ausencia de enlace bloquea la generación de la OC. |
| **RN-GLO-001** | Auditoría Inmutable | Todo enlace visualiza de forma transparente e inalterable la fecha y el usuario de registro original para propósitos de fiscalización contable. |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y token JWT con scope `mas_despliegue:presupuesto:subproyecto_linea:read`. |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Configuración Subproyecto - Línea OPEX"]) --> ValidaPermisos{"¿Usuario autenticado<br>y con scope read?"}
    ValidaPermisos -- No --> DeniegaAcceso["Mostrar MSG-MAS-SEC-002 / HTTP 403 Forbidden"]
    DeniegaAcceso --> FinError(["🔴 Acceso Bloqueado"])

    ValidaPermisos -- Sí --> CargaCatalogos["Cargar catálogos para filtros (Subproyectos, Líneas OPEX, Fases)"]
    CargaCatalogos --> CargaInicial["Invocación GET /presupuesto/subproyectos-lineas (Página 1, Size=25)"]
    CargaInicial --> MuestraGrilla["Renderizar Grilla tblEnlacesSubproyectoLinea:<br>SUBPROYECTO | LÍNEA OPEX | FASE | CECO | CUENTA | ÁREA FUNCIONAL | ACCIÓN"]
    MuestraGrilla --> MuestraToast["Desplegar MSG-MAS-SUC-061 con total de registros"]

    MuestraGrilla --> Interaccion{"Acción del Usuario"}
    
    Interaccion -- Seleccionar Filtros --> AplicaFiltros["Gestor elige Subproyecto, Línea o Fase y pulsa 'Filtrar'"]
    AplicaFiltros --> ConsultaFiltrada["GET con query params idSubproyecto, idLineaOpex, idFase"]
    ConsultaFiltrada --> HayResultados{"¿Existen asignaciones?"}
    HayResultados -- Sí --> MuestraGrilla
    HayResultados -- No --> MuestraVacio["Desplegar estado vacío con MSG-MAS-ERR-061"]
    MuestraVacio --> Interaccion

    Interaccion -- Limpiar Filtros --> ResetFiltros["Limpiar selectores y recargar consulta inicial"]
    ResetFiltros --> CargaInicial

    Interaccion -- Clic en 'Asignar Subproyecto' --> AbreAsignacion["Abrir Modal de Asignación Unitaria (HU-MAS-062)"]
    Interaccion -- Clic en 'Carga Masiva' --> AbreCarga["Abrir Modal de Carga Masiva Excel (HU-MAS-063)"]
    Interaccion -- Clic en Icono Papelera --> AbreDesvinculacion["Abrir Diálogo de Confirmación de Desvinculación (HU-MAS-064)"]
```

---

## 5. Especificación de la Interfaz de Usuario (UI/UX Funcional)

### 5.1. Estructura y Navegación
- **Ruta de Acceso en Menú:** `Gestión Administrativa` $\rightarrow$ `Presupuesto OPEX` $\rightarrow$ `Configuración Subproyecto - Línea OPEX`.
- **Ruta del Frontend:** `/presupuesto/linea-opex/subproyectos`.

### 5.2. Componentes de la Pantalla

#### A. Barra de Navegación y Herramientas Superiores
- **Breadcrumb:** `Inicio` > `Presupuesto` > `Configuración Subproyecto - Línea OPEX`.
- **Título de la Vista:** *"Configuración de Subproyecto y Línea Presupuestaria OPEX"*.
- **Subtítulo:** *"Matriz de vinculación entre subproyectos técnicos, líneas de financiamiento anuales y ternas contables para compras OPEX"*.
- **Botón `btnAbrirModalAsignacion` ("+ Asignar Subproyecto"):**
  - Acción: Abre el modal `#modalAddSubproyectoLinea` para el enlace unitario (`HU-MAS-062`).
  - Visibilidad: Condicionada a roles con permisos de escritura.
- **Botón `btnAbrirModalImportacion` ("Carga Masiva Excel"):**
  - Acción: Abre el modal `#modalImportSubproy` para la importación batch (`HU-MAS-063`).

#### B. Panel de Filtros de Búsqueda (`pnlFiltrosSubproyectoLinea`)
Tarjeta superior que agrupa los controles de filtrado desplegables:
- **`cboFiltroSubproyecto` (Selector Desplegable):** Lista de subproyectos técnicos activos con buscador por texto (ej. `MÓVIL PIN 2026`).
- **`cboFiltroLineaOpex` (Selector Desplegable):** Catálogo de líneas de gasto operativo (ej. `LÍNEA SBE MANTENIMIENTO`).
- **`cboFiltroFase` (Selector Desplegable):** Catálogo de fases anuales presupuestarias (ej. `2026`).
- **`btnFiltrarEnlaces` (Botón Principal):** Ejecuta la consulta filtrada y activa el indicador de carga (`spnCargandoEnlaces`).
- **`btnLimpiarFiltros` (Botón Secundario):** Limpia los tres selectores y recarga la grilla completa con todas las relaciones activas.

#### C. Grilla de Asignaciones (`tblEnlacesSubproyectoLinea`)
Tabla interactiva con paginación (10, 25, 50, 100 registros) y ordenamiento reactivo por columnas:
1. `SUBPROYECTO`: Nombre del subproyecto técnico asignado.
2. `LÍNEA OPEX`: Descripción formal de la línea presupuestaria de gasto corriente.
3. `FASE`: Año de la fase presupuestaria vinculada.
4. `CECO`: Centro de Costos de la terna contable en tipografía monoespaciada.
5. `CUENTA`: Código numérico de la cuenta contable de imputación.
6. `ÁREA FUNCIONAL`: Código del área funcional en mayúsculas.
7. `ACCIÓN`: Botón/icono de papelera (`icnAccionDesvincular`) que despliega el modal de confirmación de desvinculación (`HU-MAS-064`).

#### D. Estado Vacío y Mensajería de Feedback
- Si la combinación de filtros no arroja asignaciones registradas, se despliega una ilustración con el texto oficial `MSG-MAS-ERR-061` (*"No se encontraron configuraciones de subproyecto para los criterios de búsqueda especificados"*).
- Al completar la carga de datos, se despliega una notificación toast informativa `MSG-MAS-SUC-061` indicando el volumen total de configuraciones encontradas.

---

## 6. Catálogo de Mensajes Funcionales del Sistema

| Código de Mensaje | Tipo | Texto Oficial del Mensaje | Causa / Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-061` | Informativo | *Configuraciones de subproyecto y línea OPEX consultadas exitosamente. Se encontraron {total} registros.* | Feedback emitido al completar la carga de asignaciones en la grilla. |
| `MSG-MAS-CFS-001` | Error | *Su sesión ha expirado, ingrese nuevamente.* | Bloqueo por sesión caducada o token JWT inválido (HTTP 401). |
| `MSG-MAS-ERR-061` | Advertencia | *No se encontraron configuraciones de subproyecto para los criterios de búsqueda especificados.* | Notificación visual cuando los filtros seleccionados no arrojan resultados. |
| `MSG-MAS-SEC-002` | Error | *Acceso denegado: no cuenta con privilegios para consultar configuraciones de línea OPEX.* | Denegación por ausencia de rol o scope requerido (HTTP 403). |

---

## 7. Escenarios de Aceptación BDD (Cucumber / Gherkin)

### Escenario 1: Consulta general exitosa de configuraciones de Subproyecto y Línea OPEX (Camino Feliz)
```gherkin
Característica: Consulta y visualización de enlaces Subproyecto - Línea OPEX
  Como Analista GETEC
  Quiero consultar la matriz de vinculaciones entre subproyectos y líneas OPEX
  Para auditar la parametrización de gasto operativo en Más Despliegue

  Escenario: Carga inicial exitosa de la matriz de enlaces
    Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:read" está autenticado
    Cuando accede a la ruta "/presupuesto/linea-opex/subproyectos"
    Entonces el sistema valida satisfactoriamente los privilegios RBAC
    Y despliega la grilla "tblEnlacesSubproyectoLinea" con las asignaciones registradas
    Y muestra las columnas SUBPROYECTO, LÍNEA OPEX, FASE, CECO, CUENTA, ÁREA FUNCIONAL y ACCIÓN
    Y emite la notificación oficial "MSG-MAS-SUC-061" con el recuento total de registros
```

### Escenario 2: Filtrado de configuraciones por Subproyecto específico
```gherkin
  Escenario: Búsqueda reactiva por subproyecto
    Dado que el usuario se encuentra en la consola de configuraciones de subproyecto
    Cuando selecciona el subproyecto "MÓVIL PIN 2026" en "cboFiltroSubproyecto" y pulsa "btnFiltrarEnlaces"
    Entonces el sistema consulta al backend con el filtro seleccionado
    Y actualiza la grilla mostrando únicamente los enlaces pertenecientes a dicho subproyecto
    Y mantiene la coherencia de la paginación según los resultados obtenidos
```

### Escenario 3: Búsqueda sin registros coincidentes en la matriz
```gherkin
  Escenario: Búsqueda filtrada que arroja cero resultados
    Dado que el usuario selecciona una combinación de filtros sin asignaciones registradas
    Cuando presiona "btnFiltrarEnlaces"
    Entonces la grilla se visualiza en estado vacío
    Y muestra el mensaje informativo "MSG-MAS-ERR-061: No se encontraron configuraciones de subproyecto para los criterios de búsqueda especificados"
```

### Escenario 4: Bloqueo de acceso por sesión expirada
```gherkin
  Escenario: Acceso con token JWT expirado
    Dado que la sesión del usuario ha expirado
    Cuando intenta consultar la consola de configuraciones
    Entonces el sistema intercepta la petición con código HTTP 401 Unauthorized
    Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-CFS-001: Su sesión ha expirado, ingrese nuevamente"
```

### Escenario 5: Restablecimiento de filtros de búsqueda
```gherkin
  Escenario: Limpieza de selectores y recarga completa
    Dado que el usuario aplicó filtros en "cboFiltroSubproyecto" y "cboFiltroFase"
    Cuando hace clic en el botón "btnLimpiarFiltros"
    Entonces el sistema limpia el contenido de todos los selectores
    Y recarga automáticamente la grilla con el listado completo de configuraciones activas
```

---

## 8. Matriz de Trazabilidad de Requerimientos (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-061-01** | Consulta general de asignaciones paginadas | RN-MAS-010 | Retorna HTTP 200 con listado paginado y orden cronológico | Crítica |
| **TC-MAS-061-02** | Filtrado por Subproyecto | Usabilidad | Retorna exclusivamente las asignaciones del subproyecto seleccionado | Alta |
| **TC-MAS-061-03** | Filtrado por Fase Anual | Usabilidad | Retorna asignaciones correspondientes al año presupuestario | Alta |
| **TC-MAS-061-04** | Carga de catálogos para selectores | UI/UX | Retorna opciones para subproyectos, líneas OPEX y fases | Media |
| **TC-MAS-061-05** | Búsqueda sin coincidencias | UI/UX | Grilla vacía con notificación `MSG-MAS-ERR-061` | Media |
| **TC-MAS-061-06** | Acceso sin token JWT o sesión caducada | RN-GLO-002 | Intercepción con HTTP 401 y redirección a login con `MSG-MAS-CFS-001` | Crítica |
| **TC-MAS-061-07** | Acceso con token carente del scope requerido | RN-GLO-002 | Retorna HTTP 403 Forbidden con `MSG-MAS-SEC-002` | Crítica |
| **TC-MAS-061-08** | Inmutabilidad de autoría y fecha | RN-GLO-001 | Grilla despliega `usuario_registro` y `fecha_registro` inalterables | Alta |
| **TC-MAS-061-09** | Restablecimiento de filtros (Limpiar) | UI/UX | Desplegables limpios y grilla recargada con todas las asignaciones | Menor |

---

## 9. Consideraciones Operativas y Supuestos de Negocio

### 9.1. Supuestos Operativos
1. **Volumetría de Asignaciones:** La matriz suele contener entre 50 y 500 configuraciones activas por año fiscal, permitiendo respuestas por debajo de 150 ms en el backend.
2. **Impacto en Flujo de Creación de Obras:** Cuando se registra una obra en estado `REGISTRADO` clasificada como OPEX, el motor de reglas valida automáticamente la existencia de un enlace activo para su subproyecto en esta matriz; de lo contrario, se bloquea la transición a `PDT. OC`.
3. **No Eliminación Física:** La desvinculación opera mediante baja lógica (`estado = 0`), preservando la trazabilidad de las obras históricas creadas bajo dicha asignación.

### 9.2. Dependencias con Otras Historias
- **Predecesora:**
  - `HU-MAS-058`: Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX.
- **Sucesoras:**
  - `HU-MAS-062`: Asignación Unitaria de Subproyecto a Línea OPEX y Combinatoria Contable.
  - `HU-MAS-063`: Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel.
  - `HU-MAS-064`: Desvinculación e Inactivación de Enlace Subproyecto - Línea OPEX con Confirmación Modal.

---

## 10. Glosario Funcional Específico

- **Subproyecto:** Unidad de gestión técnica de red móvil que agrupa obras con similar naturaleza constructiva o contractual (ej. Planta Interna, Modernización LTE, SBE).
- **Línea OPEX:** Bolsa presupuestaria asignada a contratos marco o servicios operativos recurrentes en Más Despliegue.
- **Fase Anual:** Ejercicio fiscal (ej. 2026) bajo el cual se programan los techos de gasto y vigencias contractuales.
- **Matriz de Asignación Subproyecto - Línea:** Regla de vinculación relacional que habilita a un subproyecto a imputar compras contra una combinatoria y línea presupuestaria específica.

