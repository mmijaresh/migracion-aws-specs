# Especificación Funcional - HU-MAS-077: Búsqueda Reactiva y Verificación de Disponibilidad Operativa de Elementos PEP

## 1. Propósito y Objetivos de Negocio

El objetivo principal de esta Historia de Usuario es proporcionar al personal de despliegue y finanzas una herramienta de búsqueda inteligente y reactiva dentro del módulo de presupuesto de Más Despliegue. Este mecanismo permite localizar rápidamente elementos PEP 1 extraídos de SAP Project System (WBS), consultar su situación administrativa y evaluar en caliente su disponibilidad presupuestal sin requerir la carga completa de la grilla de datos ni búsquedas manuales exhaustivas.

```mermaid
flowchart TD
    subgraph UI ["Interacción del Usuario"]
        A["Operador ingresa texto en buscador<br>(mínimo 3 caracteres)"] --> B["Espera de inactividad de 300 ms (Debounce)"]
        B --> C["Activación de indicador visual de búsqueda"]
    end

    subgraph Core ["Motor de Búsqueda y Validación"]
        C --> D["Ejecución de consulta asíncrona"]
        D --> E{"¿Existen coincidencias?"}
        E -- No --> F["Despliega mensaje informativo:<br>Elemento no existe en SAP WBS"]
        E -- Sí --> G["Despliega panel de autocompletado<br>(Hasta 20 coincidencias)"]
        G --> H["Evalúa aptitud de cada elemento:<br>Situación == LIBERADO y Saldo &gt; 0"]
    end

    subgraph Selection ["Acción Posterior"]
        H --> I["Operador hace clic en tarjeta de PEP"]
        I --> J["Filtra consola principal de PEPs<br>y emite notificación de éxito"]
    end
```

---

## 2. Actores y Roles de Usuario

- **Gestor Integratel (Despliegue):** Consulta elementos PEP para validar su existencia y suficiencia antes de asignarlos a bolsas o asociarlos a planes de obra.
- **Analista GETEC (Finanzas):** Supervisa el estado de liberación de los códigos WBS en SAP y verifica el remanente disponible.
- **Supervisor de Finanzas:** Audita la consistencia entre los fondos asignados en SAP y la disponibilidad para compromisos CAPEX.
- **Administrador del Sistema:** Posee permisos globales de consulta y soporte transversal sobre el módulo presupuestal.

---

## 3. Precondiciones y Disparadores

### Precondiciones
1. El usuario debe encontrarse debidamente autenticado en la plataforma con una sesión activa.
2. El usuario debe poseer el rol asignado (`ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR`).
3. El catálogo de elementos PEP debe haber sido previamente sincronizado desde SAP ERP PS en la base de datos de Más Despliegue.

### Disparadores
- El usuario ingresa 3 o más caracteres en el cuadro de búsqueda `txtBuscadorPepOrigen`.
- El usuario presiona la tecla `Enter` o hace clic en el botón de búsqueda directa `btnBuscarPepOrigen`.

---

## 4. Matriz de Controles y Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|:---:|---|---|
| `txtBuscadorPepOrigen` | Cuadro de Búsqueda Reactiva | Sí | Captura el código o fragmento del código PEP. Eventos `input`, `blur`. | Valida longitud mínima de 3 caracteres; aplica retardo (debounce) de 300 ms; insensible a mayúsculas y minúsculas. |
| `btnBuscarPepOrigen` | Botón de Acción | No | Ejecuta la búsqueda inmediata omitiendo el debounce. Evento `click`. | Dispara la búsqueda forzada y despliega el panel de sugerencias. |
| `btnLimpiarBusquedaPep` | Botón de Acción | No | Limpia el texto ingresado y cierra los resultados. Evento `click`. | Restablece el buscador, oculta el menú desplegable y limpia los filtros de la consola. |
| `pnlResultadosBusquedaPep` | Panel Desplegable Flotante | Sí | Contenedor de la lista de coincidencias encontradas. | Se despliega anclado bajo el input; muestra hasta 20 tarjetas de resultado ordenadas por relevancia. |
| `crdItemPepResultado` | Tarjeta de Resumen en Lista | No | Muestra los atributos clave de cada elemento PEP coincidente. Evento `click`. | Presenta código PEP 1, proyecto de origen, saldo temporal y badges de estado. |
| `lblResultadoPep1` | Etiqueta de Texto | Sí | Muestra el código del elemento PEP 1. | Formato destacado tipográfico monoespaciado. |
| `lblResultadoMontoTemporal` | Etiqueta Numérica | Sí | Exhibe el saldo temporal disponible en SAP. | Formato numérico con separador de miles y decimales (`S/ #,##0.00`). |
| `bdgDisponibilidadSaldo` | Badge Semántico | Sí | Comunica si el elemento cuenta con fondos disponibles. | Verde (`DISPONIBLE`) si el saldo es mayor a cero; rojo (`SIN FONDOS`) si el saldo es cero o negativo. |
| `bdgSituacionResultado` | Badge Semántico | Sí | Refleja el estado administrativo reportado por SAP PS. | Verde (`LIBERADO`), rojo (`BLOQUEADO`), gris (`CERRADO`). |
| `spnBuscandoPep` | Indicador de Progreso | No | Señal visual animada de consulta en curso. | Se muestra a la derecha del campo mientras la consulta está activa. |
| `lblMensajeSinResultados` | Etiqueta Informativa | No | Notifica cuando no existen registros coincidentes. | Muestra el mensaje oficial `MSG-MAS-ERR-077` en tono neutro. |
| `tstNotificacionBusquedaPep` | Notificación Flotante (Toast) | No | Informa al usuario la selección exitosa del elemento. | Presenta el mensaje `MSG-MAS-SUC-077` durante 4 segundos. |

---

## 5. Reglas de Negocio Específicas

### RN-MAS-010: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX
La búsqueda y validación de elementos PEP aplica con exclusividad a estructuras de inversión de capital (CAPEX). No se permite la consulta de cuentas contables OPEX mediante este componente.

### RN-MAS-013: Gobernanza de Bolsas Presupuestales y Aptitud de PEP
Para que un elemento PEP sea apto para su vinculación presupuestal o asignación a bolsas de obra, debe cumplir simultáneamente:
1. Su situación administrativa en SAP debe ser exactamente `LIBERADO`.
2. Su saldo monetario temporal remanente debe ser estrictamente mayor a cero (`Monto Temporal > S/ 0.00`).

Si el elemento se encuentra en situación `BLOQUEADO` o `CERRADO`, o su saldo temporal es $\le 0$, el componente lo mostrará identificado con badge de no disponibilidad e inhabilitará su selección directa para nuevas imputaciones.

### RN-MAS-022: Validación de Disponibilidad Presupuestal en Tiempo Real
La consulta verifica la información sincronizada de SAP PS para evitar comprometer fondos inexistentes o sobregirados en la creación de bolsas de proyectos.

### RN-GLO-001: Auditoría Inmutable
Cada interacción de búsqueda que resulte en la selección de un PEP queda registrada en la bitácora de auditoría del sistema con el identificador del usuario, perfil y fecha/hora exacta.

### RN-GLO-002: Prerrequisito de Autenticación y Rol Activo RBAC/JWT
El acceso al servicio de búsqueda requiere que el operador cuente con una sesión autenticada válida y posea el permiso explícito de lectura del catálogo de PEPs de Más Despliegue.

---

## 6. Mensajería del Sistema

| Código de Mensaje | Tipo | Texto Oficial | Condición de Despliegue |
|---|:---:|---|---|
| `MSG-MAS-SUC-077` | Éxito | *"Búsqueda de PEP completada. Elemento {pep1} disponible con saldo temporal de S/ {monto_temporal}."* | Se despliega en notificación toast al hacer clic en un elemento apto de la lista. |
| `MSG-MAS-ERR-077` | Informativo / Alerta | *"El código de elemento PEP ingresado no existe en los registros de SAP WBS o se encuentra inactivo."* | Se muestra en el panel flotante cuando la búsqueda no arroja coincidencias en la base de datos. |
| `MSG-MAS-POR-001` | Error de Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Aparece si el token de autenticación del usuario ha caducado durante la consulta. |

---

## 7. Flujo Operativo y Casos de Uso

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant Interfaz as Buscador Reactivo (Angular 18+)
    participant Motor as Motor de Consulta Backend
    participant Consola as Consola PEPs Disponibles (HU-MAS-076)

    Operador->>Interfaz: Digita código PEP en txtBuscadorPepOrigen (ej. "P-2024")
    Note over Interfaz: Espera 300 ms de inactividad (Debounce)
    Interfaz->>Motor: Envía solicitud de búsqueda con texto ingresado
    Motor->>Motor: Filtra catálogo por coincidencia de texto
    
    alt Coincidencias encontradas
        Motor-->>Interfaz: Retorna lista de elementos PEP (máximo 20)
        Interfaz-->>Operador: Despliega pnlResultadosBusquedaPep con tarjetas y badges
        Operador->>Interfaz: Hace clic sobre el elemento deseado (crdItemPepResultado)
        Interfaz->>Consola: Aplica filtro directo sobre la grilla principal
        Interfaz-->>Operador: Muestra toast MSG-MAS-SUC-077 y cierra panel
    else Sin coincidencias
        Motor-->>Interfaz: Retorna resultado vacío (0 coincidencias)
        Interfaz-->>Operador: Muestra etiqueta lblMensajeSinResultados con MSG-MAS-ERR-077
    end
```

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-MAS-077 @smoke @happy_path
Escenario: Búsqueda reactiva exitosa de elemento PEP por código WBS
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y permiso de consulta está autenticado
  Cuando digita "P-2026-001" en el campo "txtBuscadorPepOrigen"
  Entonces el sistema espera 300 ms de inactividad
  Y activa el spinner "spnBuscandoPep" mientras realiza la consulta
  Y despliega el panel "pnlResultadosBusquedaPep" con las coincidencias encontradas
  Y muestra la tarjeta "crdItemPepResultado" con el código "P-2026-001", saldo temporal y situación "LIBERADO"

@HU-MAS-077 @happy_path @selection
Escenario: Selección de PEP coincidente y actualización contextual
  Dado que el panel de autocompletado muestra el PEP "P-2026-001-01" en estado LIBERADO con saldo disponible
  Cuando el operador hace clic en dicha opción
  Entonces el sistema cierra el panel de autocompletado
  Y propaga el filtro a la grilla principal de la consola
  Y emite la notificación toast "MSG-MAS-SUC-077" informando la disponibilidad del PEP

@HU-MAS-077 @negative @not_found
Escenario: Búsqueda sin coincidencias en SAP WBS
  Dado que el operador ingresa un código inexistente "P-9999-INEXISTENTE"
  Cuando transcurre el tiempo de debounce
  Entonces el sistema detecta que no existen coincidencias
  Y el panel de autocompletado muestra la etiqueta informativa "lblMensajeSinResultados" con el texto oficial "MSG-MAS-ERR-077"

@HU-MAS-077 @alternative @clear
Escenario: Limpieza del campo de búsqueda reactiva
  Dado que el usuario tiene ingresada una cadena de texto en el buscador y el panel de resultados visible
  Cuando hace clic en el botón "btnLimpiarBusquedaPep" o borra el texto
  Entonces el cuadro de texto se vacía
  Y el panel de resultados se cierra inmediatamente
  Y la grilla principal restaura la vista sin filtros
```

---

## 9. Manejo de Errores y Excepciones Funcionales

- **Entrada menor a 3 caracteres:** El sistema no dispara la petición remota y no despliega el panel, preservando el rendimiento de red y base de datos.
- **Pérdida de conectividad:** Si la consulta asíncrona falla por interrupción de red, se oculta el indicador de progreso y se muestra una advertencia no bloqueante indicando que no fue posible obtener resultados en tiempo real.
- **Sesión expirada:** Si el token expira mientras el usuario interactúa con el buscador, se muestra el mensaje `MSG-MAS-POR-001` y se redirige a la pantalla de inicio de sesión institucional.

---

## 10. Requisitos de Accesibilidad y Usabilidad

- **Navegación completa por teclado:** El usuario puede desplazarse entre las opciones del panel de autocompletado utilizando las flechas de dirección (`Arriba` / `Abajo`) y confirmar la selección mediante la tecla `Enter`.
- **Cierre intuitivo:** El panel flotante se cierra automáticamente al presionar la tecla `Escape` o al hacer clic fuera del área del buscador.
- **Contraste y legibilidad:** Los badges de estado utilizan combinaciones de color de alto contraste aptas para accesibilidad WCAG 2.1 AA (verde esmeralda para liberado/disponible, ámbar para bloqueado y gris para cerrado).
- **Lectores de pantalla:** El campo dispone de atributos ARIA (`aria-autocomplete="list"`, `aria-expanded`, `aria-activedescendant`) para comunicar cambios de estado a herramientas de asistencia.

