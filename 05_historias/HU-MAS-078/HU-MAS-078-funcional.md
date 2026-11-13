# Especificación Funcional - HU-MAS-078: Consola y Mantenimiento de la Matriz Relacional PEP 2 y Grafo de Operación SAP

## 1. Propósito y Objetivos de Negocio

El objetivo principal de esta Historia de Usuario es proporcionar a las áreas de Despliegue (Integratel) y Finanzas (GETEC) una consola centralizada para la administración y consulta de la matriz relacional entre elementos de posición secundaria (**PEP 2**) y números de **Grafo de Operación SAP WBS** (módulo legacy `mspg`).

Esta parametrización constituye una pieza clave de la arquitectura financiera de Más Despliegue: asegura que toda obra de infraestructura móvil (Itemplan CAPEX) liquide sus órdenes de compra, suministros y servicios en la actividad de red exacta configurada dentro del módulo Project System (PS) de SAP ERP, evitando desvíos contables e imputaciones erróneas.

```mermaid
flowchart TD
    subgraph UI ["Consola de Administración /mspg"]
        A["Acceso a la Consola Matriz PEP 2 y Grafos"] --> B["Selección de Pestaña de Trabajo"]
        B --> C["Pestaña: PEP 2 y Grafo SAP"]
        B --> D["Pestaña: PEP 1 por Subproyecto"]
    end

    subgraph Operation ["Operativa de Mantenimiento"]
        C --> E["Filtros por PEP 2 o Grafo de Operación"]
        E --> F["Grilla Interactiva de Relaciones Vigentes"]
        F --> G{"Acción del Operador"}
        G -- Crear Nueva Relación --> H["Abre Modal de Vinculación"]
        G -- Editar Grafo Existente --> I["Abre Modal en Modo Edición"]
    end

    subgraph Validation ["Validaciones y Cierre"]
        H --> J["Validación Formato PEP 2 (3 dígitos finales) y Grafo Numérico"]
        I --> J
        J --> K["Diálogo de Confirmación"]
        K --> L["Actualización de la Matriz y Notificación Toast"]
    end
```

---

## 2. Actores y Roles de Usuario

- **Gestor Integratel (Despliegue):** Responsable de registrar y mantener actualizadas las vinculaciones entre las posiciones técnicas secundarias y los grafos de operación definidos para la ingeniería móvil.
- **Analista GETEC (Finanzas):** Supervisa la estructura WBS de los proyectos CAPEX y audita que cada subproyecto cuente con su grafo SAP correspondiente antes de autorizar órdenes de compra.
- **Supervisor de Finanzas:** Aprueba modificaciones extraordinarias en las matrices de asignación contable.
- **Administrador del Sistema:** Custodia los permisos de acceso y brinda soporte operativo transversal.

---

## 3. Precondiciones y Disparadores

### Precondiciones
1. El usuario debe contar con credenciales corporativas activas y los roles autorizados (`ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR`).
2. Los elementos PEP 1 de nivel superior deben existir y encontrarse debidamente sincronizados en el sistema.
3. El número de Grafo de Operación debe haber sido creado previamente en el sistema SAP ERP PS.

### Disparadores
- El operador ingresa a la opción de menú "Matriz Subproyecto, PEP y Grafo" (`/presupuesto/subproyecto-pep-grafo` o ruta legacy `/mspg`).
- El operador presiona el botón "Vincular PEP 2 a Grafo" o hace clic en el icono de edición de una fila existente.

---

## 4. Matriz de Controles y Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|:---:|---|---|
| `tabPepGrafo` | Pestaña de Navegación | Sí | Conmuta a la matriz de relaciones PEP 2 y Grafo. Evento `click`. | Despliega grilla `tblPepGrafo` y controles de filtro. |
| `tabPep1Subproyecto` | Pestaña de Navegación | No | Conmuta a la consulta de PEP 1 por Subproyecto. Evento `click`. | Despliega grilla `tblPep1Subproyecto`. |
| `pnlFiltrosPepGrafo` | Panel Contenedor | Sí | Agrupa los filtros de búsqueda superior y botón de alta. | Tarjeta con borde y sombra suave. |
| `txtFiltroPep2` | Cuadro de Texto | No | Filtra por código de elemento PEP 2. Eventos `input`, `blur`. | Búsqueda por subcadena alfanumérica insensible a mayúsculas. |
| `txtFiltroGrafoSap` | Cuadro de Texto Numérico | No | Filtra por número de Grafo de Operación. Eventos `input`, `blur`. | Permite únicamente caracteres numéricos. |
| `btnFiltrarPepGrafo` | Botón de Acción Principal | Sí | Ejecuta la consulta con los filtros seleccionados. Evento `click`. | Refresca el listado de la grilla. |
| `btnLimpiarFiltrosPepGrafo` | Botón de Acción Secundaria | No | Restablece los filtros a valores vacíos. Evento `click`. | Limpia los campos y recarga la grilla completa. |
| `btnAbrirModalAddPepGrafo` | Botón de Acción Modal | No | Abre el diálogo `#mdlAddPepGrafo` en modo creación. Evento `click`. | Solo visible para usuarios con permisos de escritura. |
| `tblPepGrafo` | Grilla de Datos Tabular | Sí | Despliega las tuplas PEP 2 y Grafo SAP registradas. Eventos `pageChange`, `sortChange`. | Grilla paginada con 4 columnas: NRO, PEP 2, GRAFO SAP y ACCIÓN. |
| `lblItemNumero` | Etiqueta Numérica | Sí | Contador correlativo de fila en grilla. | Consecutivo numérico ascendente (1, 2, 3...). |
| `lblPep2` | Etiqueta de Texto | Sí | Código de la posición PEP 2 WBS. | Formato monoespaciado destacado (ej. `P-2026-001-01-001`). |
| `lblGrafoSap` | Etiqueta de Texto | Sí | Número de Grafo de Operación en SAP PS. | Formato numérico (ej. `400012345`). |
| `icnEditarPepGrafo` | Icono Interactivo | No | Abre el modal en modo edición para la fila seleccionada. Evento `click`. | Carga el PEP 2 como solo lectura y permite editar el grafo. |
| `mdlAddPepGrafo` | Diálogo Modal | Sí | Ventana flotante para alta o actualización de relación. | Bloquea la interacción de fondo (backdrop). |
| `txtModalPep2` | Cuadro de Texto en Modal | Sí | Captura el código PEP 2 WBS. Eventos `input`, `blur`. | En alta: editable, valida 3 dígitos correlativos finales (`RN-MAS-017`). En edición: solo lectura. |
| `txtModalGrafoSap` | Cuadro de Texto Numérico | Sí | Captura el número de Grafo SAP. Eventos `input`, `blur`. | Obligatorio, longitud de 6 a 12 dígitos numéricos. |
| `dlgConfirmarPepGrafo` | Diálogo de Confirmación | Sí | Solicita confirmación explícita antes de guardar. | Despliega el mensaje oficial `MSG-MAS-CNF-078`. |
| `btnGuardarPepGrafo` | Botón de Acción en Modal | Sí | Dispara la confirmación y guarda en el sistema. Evento `click`. | Deshabilitado si el formulario tiene errores de validación. |
| `btnCancelarPepGrafo` | Botón de Descarte en Modal | No | Cierra el modal sin guardar cambios. Evento `click`. | Descarta modificaciones y devuelve el foco a la grilla. |
| `tstNotificacionPepGrafo` | Notificación Flotante (Toast) | No | Informa el resultado exitoso de la operación. | Muestra el mensaje oficial `MSG-MAS-SUC-078`. |

---

## 5. Reglas de Negocio Específicas

### RN-MAS-010: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX
La matriz relacional de PEPs y Grafos de Operación aplica con exclusividad a estructuras de inversión de capital (CAPEX) correspondientes al despliegue de infraestructura móvil.

### RN-MAS-013: Gobernanza de Bolsas Presupuestales y Estructuras WBS
Todo elemento PEP 2 debe subordinarse jerárquicamente a una posición de nivel 1 (PEP 1) debidamente catalogada y habilitada en el sistema.

### RN-MAS-017: Inicialización del Correlativo Base PEP 2 (001)
La terminación del correlativo de la posición secundaria PEP 2 debe respetar estrictamente el formato numérico de tres dígitos con relleno de ceros a la izquierda (ej. `001`, `002`, `003`), garantizando la compatibilidad con las transacciones de liquidación en SAP PS. El sistema rechaza códigos con terminaciones alfabéticas o con cantidad diferente de dígitos.

### RN-GLO-001: Auditoría Inmutable
Toda operación de creación o modificación sobre la matriz registra el identificador del usuario, rol operativo, dirección de red y fecha/hora exacta del servidor.

### RN-GLO-002: Prerrequisito de Autenticación y Rol Activo RBAC/JWT
El acceso de lectura a la consola exige el permiso `mas_despliegue:presupuesto:pep_grafo:read`. Las acciones de alta y modificación requieren adicionalmente el permiso `mas_despliegue:presupuesto:pep_grafo:write`.

---

## 6. Mensajería del Sistema

| Código de Mensaje | Tipo | Texto Oficial | Condición de Despliegue |
|---|:---:|---|---|
| `MSG-MAS-SUC-078` | Éxito | *"Relación PEP 2 y Grafo SAP registrada/actualizada exitosamente."* | Aparece en notificación toast tras guardar o modificar una relación en la matriz. |
| `MSG-MAS-CNF-078` | Confirmación | *"¿Está seguro de asociar el elemento PEP 2 {pep2} al Grafo SAP {grafo}?"* | Se muestra en el diálogo de confirmación antes de impactar el cambio en base de datos. |
| `MSG-MAS-ERR-078` | Error de Validación | *"El código PEP 2 debe cumplir con el formato oficial WBS y el Grafo SAP debe ser numérico."* | Aparece en el formulario si el código PEP 2 no finaliza en 3 dígitos o si el grafo contiene letras. |
| `MSG-MAS-SPG-001` | Error de Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Notifica caducidad del token de seguridad y redirige al login. |
| `MSG-MAS-SPG-002` | Error Técnico | *"Error al consultar la matriz de Subproyectos, PEPs y Grafos."* | Se despliega si la consulta de datos al servidor falla por indisponibilidad de backend. |

---

## 7. Flujo Operativo y Casos de Uso

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant Interfaz as Consola /mspg (Angular 18+)
    participant Modal as Modal mdlAddPepGrafo
    participant Dialogo as Diálogo Confirmación
    participant Backend as Backend ms-obras-mas-despliegue

    Operador->>Interfaz: Ingresa a la consola de PEP 2 y Grafos
    Interfaz->>Backend: GET /pep-grafo (solicita listado)
    Backend-->>Interfaz: Retorna tuplas registradas
    Interfaz-->>Operador: Renderiza grilla con columnas NRO, PEP 2, GRAFO y ACCIONES
    
    alt Alta de nueva vinculación
        Operador->>Interfaz: Hace clic en "Vincular PEP 2 a Grafo"
        Interfaz->>Modal: Abre formulario en modo creación
        Operador->>Modal: Ingresa PEP 2 (valida formato 3 dígitos) y Grafo SAP
        Operador->>Modal: Clic en "Guardar"
        Modal->>Dialogo: Muestra confirmación MSG-MAS-CNF-078
        Operador->>Dialogo: Clic en "Aceptar"
        Dialogo->>Backend: POST /pep-grafo con payload
        Backend-->>Dialogo: HTTP 201 Created
        Dialogo->>Modal: Cierra modal
        Modal->>Interfaz: Emite toast MSG-MAS-SUC-078 y recarga grilla
    else Edición de Grafo existente
        Operador->>Interfaz: Clic en icono de edición de una fila
        Interfaz->>Modal: Abre formulario con PEP 2 de solo lectura
        Operador->>Modal: Modifica número de Grafo SAP y presiona "Guardar"
        Modal->>Dialogo: Muestra confirmación MSG-MAS-CNF-078
        Operador->>Dialogo: Clic en "Aceptar"
        Dialogo->>Backend: PUT /pep-grafo/{id} con nuevo grafo
        Backend-->>Dialogo: HTTP 200 OK
        Dialogo->>Modal: Cierra modal
        Modal->>Interfaz: Emite toast MSG-MAS-SUC-078 y actualiza grilla
    end
```

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-MAS-078 @smoke @happy_path
Escenario: Consulta general exitosa de la matriz PEP 2 y Grafo SAP
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_grafo:read" está autenticado
  Cuando accede a la ruta "/presupuesto/subproyecto-pep-grafo"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblPepGrafo" con las asociaciones vigentes
  Y muestra las columnas NRO, PEP 2, GRAFO SAP y ACCIÓN

@HU-MAS-078 @happy_path @create
Escenario: Registro exitoso de nueva relación PEP 2 y Grafo de Operación SAP
  Dado que el operador abrió el modal "mdlAddPepGrafo" en modo creación
  Cuando ingresa el código "P-2026-001-01-001" en "txtModalPep2"
  Y escribe el número de grafo "4000889911" en "txtModalGrafoSap"
  Y presiona el botón "btnGuardarPepGrafo"
  Y confirma la operación en el diálogo "dlgConfirmarPepGrafo"
  Entonces el sistema valida el formato de 3 dígitos del correlativo PEP 2 según "RN-MAS-017"
  Y persiste el registro en la entidad "pep2_grafo"
  Y cierra el diálogo modal
  Y muestra la notificación toast de éxito "MSG-MAS-SUC-078"
  Y actualiza la grilla reflejando la nueva asociación registrada

@HU-MAS-078 @happy_path @update
Escenario: Actualización de número de Grafo SAP para un PEP 2 existente
  Dado que existe una asociación para el PEP 2 "P-2026-001-01-001" con grafo "4000111122"
  Cuando el operador pulsa el icono de edición en dicha fila
  Entonces se abre el modal "mdlAddPepGrafo" mostrando el PEP 2 en modo solo lectura
  Cuando actualiza el número de grafo a "4000999988" y confirma el formulario
  Entonces el sistema actualiza el registro en "pep2_grafo"
  Y cierra el modal y despliega la confirmación "MSG-MAS-SUC-078"
  Y la grilla muestra el nuevo número de grafo actualizado

@HU-MAS-078 @negative @validation
Escenario: Validación de formato estricto de correlativo PEP 2
  Dado que el usuario tiene abierto el formulario en el modal "mdlAddPepGrafo"
  Cuando ingresa un código PEP 2 que no termina en 3 dígitos numéricos o deja el grafo vacío
  Entonces el formulario marca los campos como inválidos
  Y muestra la alerta reactiva "MSG-MAS-ERR-078"
  Y el botón "btnGuardarPepGrafo" permanece deshabilitado

@HU-MAS-078 @alternative @cancel
Escenario: Cancelación voluntaria del registro sin guardar cambios
  Dado que el operador ingresó datos en el modal de asociación
  Cuando presiona el botón "btnCancelarPepGrafo" o la tecla Escape
  Entonces el diálogo se cierra inmediatamente
  Y la base de datos no sufre alteraciones
```

---

## 9. Manejo de Errores y Excepciones Funcionales

- **Intento de duplicación de PEP 2:** Si el usuario intenta registrar un PEP 2 que ya se encuentra asociado a un grafo en la base de datos, el sistema rechaza la operación informando que el elemento ya cuenta con una vinculación activa y sugiere usar la opción de edición.
- **Formato inválido de Grafo:** Si se ingresan caracteres no numéricos o una cantidad de dígitos menor a 6 o mayor a 12 en el campo de Grafo SAP, el sistema bloquea el envío y subraya el campo en rojo indicando el error.
- **Pérdida de privilegios:** Si un usuario con permiso de solo lectura intenta forzar una invocación de guardado, la operación es denegada con un mensaje de permisos insuficientes.

---

## 10. Requisitos de Accesibilidad y Usabilidad

- **Foco dinámico en diálogo modal:** Al abrirse el modal `mdlAddPepGrafo`, el cursor se posiciona automáticamente en el primer campo editable (`txtModalPep2` en creación o `txtModalGrafoSap` en edición).
- **Atajos de teclado:** Soporte para confirmación con `Ctrl + Enter` dentro del formulario y cancelación mediante tecla `Escape`.
- **Estructura semántica de tablas:** La grilla dispone de encabezados con atributos `scope="col"` y etiquetas ARIA para garantizar compatibilidad con lectores de pantalla.
- **Contraste cromático:** Los botones de acción principal, iconos interactivos y badges de estado cumplen con los estándares de contraste WCAG 2.1 nivel AA.

