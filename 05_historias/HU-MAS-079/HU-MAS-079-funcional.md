# Especificación Funcional - HU-MAS-079: Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP

## 1. Propósito y Objetivos de Negocio

El objetivo principal de esta Historia de Usuario es dotar a las áreas de Despliegue Móvil (Integratel) y Finanzas (GETEC) de una bandeja de supervisión y auditoría en la consola de matriz relacional (`/mspg`). Esta herramienta permite rastrear la asignación de cada obra física individual (**Itemplan**) al número de **Grafo de Operación SAP PS** que canaliza sus consumos y liquidaciones financieras.

A través de esta grilla, el operador valida que la obra cuenta con una posición técnica WBS debidamente asociada antes de autorizar la emisión de adendas de edición (`HU-MAS-023`), compras complementarias o certificaciones finales en SAP ERP, mitigando contingencias de rechazo contable.

```mermaid
flowchart TD
    subgraph UI ["Consola de Auditoría /mspg"]
        A["Acceso a Pestaña: tabItemplanGrafo"] --> B["Filtros por Itemplan, PEP 2 o Grafo"]
        B --> C["tblItemplanGrafo (Grilla Paginada)"]
    end

    subgraph Operations ["Supervisión Operativa"]
        C --> D["Verificación de Código Itemplan"]
        C --> E["Validación de PEP 2 y Grafo SAP"]
        C --> F["Auditoría de Subproyecto y Estado de Obra"]
    end

    subgraph Integration ["Pre-condición para Procesos Posteriores"]
        D --> G["Atención de Adendas de Edición (HU-MAS-023)"]
        E --> H["Liquidación y Certificación en SAP ERP"]
        F --> I["Generación de Notificación MSG-MAS-SUC-079"]
    end
```

---

## 2. Actores y Roles de Usuario

- **Gestor Integratel (Despliegue):** Consulta el estado de asignación de grafos sobre obras móviles en curso para verificar que la ingeniería se impute en la operación técnica correcta.
- **Analista GETEC (Finanzas):** Audita la correspondencia entre el Itemplan y el grafo WBS antes de proceder con el cierre de obras o la emisión de órdenes de compra.
- **Supervisor de Finanzas:** Supervisa la cartera global de proyectos móviles e identifica inconsistencias en la liquidación.
- **Administrador del Sistema:** Otorga permisos de consulta y brinda soporte operativo.

---

## 3. Precondiciones y Disparadores

### Precondiciones
1. El usuario debe encontrarse autenticado en la plataforma y poseer los roles autorizados (`ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR`).
2. Las obras (Itemplans) deben estar registradas en el módulo de despliegue y asociadas a un subproyecto móvil.
3. La matriz de PEP 2 y Grafos SAP debe encontrarse previamente configurada para el subproyecto (`HU-MAS-078`).

### Disparadores
- El operador selecciona la pestaña "Itemplan y Grafos" (`tabItemplanGrafo`) dentro de la consola `/mspg`.
- El operador ingresa un criterio de búsqueda (código de Itemplan, PEP 2 o Grafo) y presiona "Filtrar".

---

## 4. Matriz de Controles y Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|:---:|---|---|
| `tabItemplanGrafo` | Pestaña de Navegación | Sí | Conmuta a la grilla de asignación Itemplan - Grafo. Evento `click`. | Despliega grilla `tblItemplanGrafo` y controles de filtro. |
| `pnlFiltrosItemplanGrafo` | Panel Contenedor | Sí | Agrupa los filtros de búsqueda por Itemplan, PEP 2 y Grafo SAP. | Tarjeta con fondo destacado y diseño responsivo. |
| `txtFiltroItemplan` | Cuadro de Texto | No | Filtra por código de obra Itemplan. Eventos `input`, `blur`. | Alfanumérico (ej. `26-3510900001`), insensible a mayúsculas. |
| `txtFiltroItemPep2` | Cuadro de Texto | No | Filtra por posición WBS PEP 2. Eventos `input`, `blur`. | Búsqueda por subcadena en el código PEP 2. |
| `txtFiltroItemGrafo` | Cuadro de Texto Numérico | No | Filtra por número de Grafo de Operación. Eventos `input`, `blur`. | Solo dígitos numéricos. |
| `btnFiltrarItemplanGrafo` | Botón de Acción Principal | Sí | Ejecuta la consulta filtrada. Evento `click`. | Activa spinner de carga y refresca los datos de la grilla. |
| `btnLimpiarFiltrosItemplan` | Botón de Acción Secundaria | No | Restablece los filtros a valores vacíos. Evento `click`. | Limpia campos y recarga la grilla completa. |
| `tblItemplanGrafo` | Grilla de Datos (MatTable) | Sí | Despliega las obras y su mapeo de grafos de liquidación. Eventos `pageChange`, `sortChange`. | Grilla paginada (10, 25, 50, 100 registros) con ordenamiento por cabeceras. |
| `lblItemNumero` | Etiqueta Numérica | Sí | Contador correlativo de fila en grilla. | Número ordinal consecutivo (1, 2, 3...). |
| `lblItemplan` | Etiqueta de Texto | Sí | Código oficial de la obra en Más Despliegue. | Tipografía monoespaciada destacada. |
| `lblItemPep2` | Etiqueta de Texto | Sí | Posición PEP 2 asociada a la obra. | Formato WBS monoespaciado. |
| `lblItemGrafoSap` | Etiqueta de Texto | Sí | Número de Grafo de Operación asignado en SAP PS. | Formato numérico destacado. |
| `lblSubproyectoObra` | Etiqueta de Texto | Sí | Subproyecto móvil al que pertenece el Itemplan. | Texto con tooltip descriptivo. |
| `bdgEstadoObra` | Badge Semántico | Sí | Estado del ciclo de vida del Itemplan. | Colores semánticos (`EN OBRA` azul, `PRE-LIQUIDADO` ámbar, `TERMINADO` verde). |
| `spnCargandoItemplanGrafo` | Indicador de Progreso | No | Señal visual de consulta asíncrona. | Spinner circular superpuesto en la grilla. |
| `tstNotificacionItemplanGrafo` | Notificación Flotante (Toast) | No | Informa el resultado exitoso de la consulta. | Despliega el mensaje oficial `MSG-MAS-SUC-079`. |

---

## 5. Reglas de Negocio Específicas

### RN-MAS-010: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX
La supervisión de grafos de imputación aplica estrictamente a obras de inversión de infraestructura móvil (CAPEX). Las órdenes de trabajo de gasto corriente OPEX no forman parte de este catálogo.

### RN-MAS-013: Gobernanza de Bolsas Presupuestales y Consistencia WBS
Cada Itemplan hereda y mantiene la estructura de grafo del subproyecto y bolsa a la que pertenece dentro de la jerarquía financiera corporativa.

### RN-MAS-017: Inicialización de Correlativo Base PEP 2 (001)
La posición PEP 2 asociada a la obra debe mantener la nomenclatura WBS normalizada con terminación numérica de tres dígitos (ej. `001`, `002`), garantizando integridad referencial con el maestro de SAP PS.

### RN-GLO-001: Auditoría Inmutable
Toda consulta o visualización de mapeos de imputación queda registrada en las bitácoras de auditoría del sistema con el identificador del usuario, rol operativo, dirección de red y fecha/hora exacta.

### RN-GLO-002: Prerrequisito de Autenticación y Rol Activo RBAC/JWT
El acceso a la grilla exige que el usuario posea una sesión autenticada vigente y cuente con el permiso explícito `mas_despliegue:presupuesto:itemplan_grafo:read`.

---

## 6. Mensajería del Sistema

| Código de Mensaje | Tipo | Texto Oficial | Condición de Despliegue |
|---|:---:|---|---|
| `MSG-MAS-SUC-079` | Éxito | *"Mapeo de Itemplans a Grafos SAP consultado exitosamente. Se encontraron {total} registros."* | Aparece en notificación toast tras completarse la carga de la grilla con resultados. |
| `MSG-MAS-SPG-001` | Error de Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Notifica la caducidad del token de autenticación del usuario. |
| `MSG-MAS-ERR-079` | Informativo / Vacío | *"No se encontraron registros de asignación Itemplan-Grafo para los criterios especificados."* | Se despliega en la grilla cuando la búsqueda no arroja coincidencias en la base de datos. |

---

## 7. Flujo Operativo y Casos de Uso

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant Interfaz as Consola /mspg (Angular 18+)
    participant Backend as Backend ms-obras-mas-despliegue
    participant BD as Aurora PostgreSQL 16

    Operador->>Interfaz: Accede a la pestaña "Itemplan y Grafos"
    Interfaz->>Backend: GET /api/v1/mas-despliegue/presupuesto/itemplan-grafo?page=0&size=20<br>(Bearer JWT)
    Backend->>BD: Ejecuta consulta de obras con join a subproyectos y grafos
    BD-->>Backend: Retorna lista de registros y total de elementos
    Backend-->>Interfaz: HTTP 200 OK con JSON paginado
    Interfaz-->>Operador: Renderiza grilla tblItemplanGrafo con badges de estado de obra
    Interfaz-->>Operador: Muestra toast informativo MSG-MAS-SUC-079

    opt Filtrado por Itemplan específico
        Operador->>Interfaz: Digita código en txtFiltroItemplan (ej. "26-3510900001")
        Operador->>Interfaz: Presiona botón "Filtrar"
        Interfaz->>Backend: GET /itemplan-grafo?itemplan=26-3510900001
        Backend->>BD: Filtra por código de obra
        BD-->>Backend: Retorna registro coincidente
        Backend-->>Interfaz: HTTP 200 OK
        Interfaz-->>Operador: Actualiza grilla exhibiendo el Itemplan y su Grafo SAP correspondiente
    end
```

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-MAS-079 @smoke @happy_path
Escenario: Consulta general exitosa de la asignación de Itemplans a Grafos SAP
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:itemplan_grafo:read" está autenticado
  Cuando accede a la pestaña "Itemplan y Grafos" en la consola de matriz relacional
  Entonces el sistema valida los privilegios de acceso
  Y despliega la grilla "tblItemplanGrafo" con el mapeo de obras
  Y muestra las columnas NRO, ITEMPLAN, SUBPROYECTO, PEP 2, GRAFO SAP y ESTADO OBRA
  Y emite la notificación oficial "MSG-MAS-SUC-079" con el recuento total de registros

@HU-MAS-079 @happy_path @filtering
Escenario: Filtrado de asignación por código de Itemplan específico
  Dado que el operador se encuentra en la grilla de Itemplans y Grafos
  Cuando ingresa el código "26-3510900001" en "txtFiltroItemplan" y presiona "btnFiltrarItemplanGrafo"
  Entonces el sistema consulta al backend Genesis con dicho parámetro
  Y actualiza la grilla mostrando únicamente el registro de la obra "26-3510900001" con su PEP 2 y Grafo asociado

@HU-MAS-079 @negative @security
Escenario: Bloqueo de acceso por sesión caducada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar la grilla de Itemplans y Grafos
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige a la pantalla de login mostrando el mensaje oficial "MSG-MAS-SPG-001"

@HU-MAS-079 @alternative @empty
Escenario: Búsqueda sin coincidencias en el mapeo de obras
  Dado que el usuario ingresa un Itemplan inexistente en el filtro
  Cuando presiona "btnFiltrarItemplanGrafo"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-079"
```

---

## 9. Manejo de Errores y Excepciones Funcionales

- **Filtro sin coincidencias:** Si los criterios ingresados no arrojan resultados, la grilla muestra el mensaje `MSG-MAS-ERR-079` en un contenedor centrado con icono informativo, sin alterar la configuración de filtros.
- **Formato inválido de Grafo:** Si en el filtro de grafo se ingresan caracteres alfabéticos, el campo no permite la digitación forzando el ingreso exclusivo de números.
- **Indisponibilidad del servicio:** Si el microservicio no responde, se presenta una notificación de error técnico permitiendo reintentar la consulta mediante el botón de refresco.

---

## 10. Requisitos de Accesibilidad y Usabilidad

- **Paginación accesible:** Controles de avance y retroceso de página con etiquetas descriptivas para lectores de pantalla.
- **Diseño responsivo:** La grilla implementa scroll horizontal en pantallas de menor resolución, manteniendo fijas las columnas críticas de Itemplan y Grafo.
- **Semántica cromática WCAG 2.1 AA:** Los badges de estado de obra utilizan contrastes legibles (azul para obras en ejecución, ámbar para pre-liquidadas y verde esmeralda para terminadas).
- **Atajos de teclado:** El operador puede pulsar `Enter` desde cualquiera de los cuadros de filtro para disparar la búsqueda de inmediato.

