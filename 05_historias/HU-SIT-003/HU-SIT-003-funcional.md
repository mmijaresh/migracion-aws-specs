---
id: HU-SIT-003-funcional
title: Especificación Funcional -- Creación manual de Código Único de Sitio desde Formulario
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites: []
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
status: Ready_for_Development
priority: High
---

# HU-SIT-003 -- Especificación Funcional
## Creación manual de Código Único de Sitio desde Formulario

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Operaciones / Administrador de Infraestructura (`ROLE_ADMIN`, `ROLE_CREADOR_CU`) con permiso explícito `crear codigo unico`.
* **Quiero:** Registrar manualmente un nuevo Código Único de Sitio mediante un formulario modal organizado en tres pestañas (`Resumen`, `Torre` y `Propietario`), ingresando su información general, ubicación geográfica, características físicas y titularidad.
* **Para:** Incorporar estaciones existentes, regularizaciones o nuevos nodos directamente al inventario oficial corporativo con validación de datos maestros y coordenadas nacionales, asegurando su disponibilidad inmediata para proyectos de obras y mantenimiento.

---

## 2. Justificación y Necesidad de Negocio

El inventario maestro de infraestructura de telecomunicaciones (Sites Inventory) requiere incorporar sitios tanto por flujos derivados de Búsqueda y Saneamiento (B&S) como por registro manual directo.
Este formulario modal ofrece:
1. **Validación Geográfica Estricta:** Verificación de límites de coordenadas WGS84 para el territorio peruano, evitando puntos en el mar o fuera de fronteras.
2. **Jerarquía Modular en 3 Pestañas:** Organización ergonómica que separa la ubicación general, la estructura física de la torre y los términos contractuales de propiedad.
3. **Comportamiento Reactivo Inteligente:** Activación condicional de campos de estación móvil exclusivamente para tipos de estación `EBC` o `HBTS`, derivando automáticamente el estado de operatividad.
4. **Validación Transversal:** Comprobación integral de campos obligatorios en las 3 pestañas al pulsar `GUARDAR`, con resaltado en rojo de las omisiones.

---

## 3. Matriz de Controles y Estructura del Formulario

### 3.1 Pestaña 1: Resumen
* **Estación General:**
  * `Nombre de Estación`: Input de texto en mayúsculas sin espacios. Botón `GENERAR NOMBRES` para sugerencias.
  * `Tipo de estación`: Selector (`EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`).
  * `Medio Tx`: Selector (`FIBRA ÓPTICA`, `SATELITAL`, `MICROONDAS`, `SIN PLAN`).
  * `Tipo de Adquisición`: Selector (`Propio`, `OIMR`).
  * `Propietario Servicio`: Razón social de la operadora.
* **Estación Móvil (Condicional para EBC/HBTS):**
  * `Estado de Requerimiento de Alta`: Selector con estados de implementación.
* **Ubicación Territorial:**
  * Selectores en cascada: `Departamento` $\rightarrow$ `Provincia` $\rightarrow$ `Distrito` $\rightarrow$ `Centro Poblado`.
  * `Latitud` y `Longitud`: Inputs numéricos validados para Perú.

### 3.2 Pestaña 2: Torre
* `Tipo de Torre`: Selector de catálogo estructural (ej: `VENTISQUERO`, `MONOPOLO`, `TORRE ARRIOSTRADA`).
* `Altura de Torre`: Input decimal obligatorio en metros ($> 0.0$).
* `Tipo de Mimetizado`: Selector de integración paisajística (ej: `PALMERA`, `ARBOL`, `SIN MIMETIZADO`).

### 3.3 Pestaña 3: Propietario
* Matriz de Titularidad desglosada en cinco componentes obligatorios:
  * Propietario de `Terreno`
  * Propietario de `Torre`
  * Propietario de `Energía`
  * Propietario de `Contenedor`
  * Propietario de `Mimetizado`

---

## 4. Catálogo Detallado de Reglas de Negocio

### `RN-SIT-001` -- Unicidad de Código Único de Sitio
El nombre asignado al sitio no puede repetirse en todo el territorio nacional. Si ya existe, se bloquea la persistencia con `MSG-SIT-ERR-001`.

### `RN-SIT-002` -- Validación de Coordenadas Geográficas Perú
Las coordenadas ingresadas deben ubicarse estrictamente dentro del marco territorial del Perú: Latitud $[-18.5, -0.0]$ y Longitud $[-81.5, -68.5]$ bajo datum WGS84 (`MSG-SIT-ERR-002`).

### `RN-SIT-012` -- Control de Acceso por Roles (RBAC)
Solo usuarios con el permiso explícito `crear codigo unico` visualizan el botón "NUEVO" y pueden enviar el formulario de alta.

### `RN-SIT-018` -- Validación Transversal al Guardar
Al presionar el botón `GUARDAR`, el sistema audita de forma síncrona los campos mandatorios de las 3 pestañas. Si existen errores, bloquea la acción, emite `MSG-SIT-ERR-005` y resalta en rojo los controles observados.

### `RN-SIT-024` -- Requerimiento Condicional de Estación Móvil
La sección de Estación Móvil aplica única y estrictamente cuando el `Tipo de estación` seleccionado es `EB`/`EBC` o `HBTS`. Para otras tipologías se deshabilita y no se exige al guardar.

### `RN-SIT-026` -- Notificación Toast Post-Creación
Tras persistir con éxito el sitio, el sistema cierra el modal, regresa a la grilla y emite un Toast verde con el mensaje: *"El código unico se ha creado correctamente."* (`MSG-SIT-SUC-002`).

---

## 5. Flujo Operativo de Creación Manual

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura"]
        A(["🟢 Inicio: Grilla Códigos Únicos"]) --> B{"¿Usuario posee permiso crear codigo unico?"}
        B -->|No| C(["🔴 Botón NUEVO Oculto"])
        B -->|Sí| D["Pulsar botón NUEVO"]
        D --> E["Abrir Formulario Modal en Pestaña: Resumen"]
    end

    subgraph S2 ["2. Diligenciamiento de Pestañas"]
        E --> F["Completar Datos Generales y Ubicación"]
        F --> G{"¿Tipo Estación es EBC o HBTS?"}
        G -->|Sí| H["Completar Sección Estación Móvil"]
        G -->|No| I["Sección Estación Móvil no requerida"]
        H --> J["Navegar a Pestaña: Torre"]
        I --> J
        J --> K["Completar Tipo de Torre y Altura"]
        K --> L["Navegar a Pestaña: Propietario"]
        L --> M["Completar Matriz de 5 Propietarios"]
    end

    subgraph S3 ["3. Validación y Guardado"]
        M --> N["Pulsar botón: GUARDAR"]
        N --> O{"¿Nombre Estación es Único?"}
        O -->|No| P["Alerta: MSG-SIT-ERR-001"]
        O -->|Sí| Q{"¿Coordenadas válidas en Perú?"}
        Q -->|No| R["Alerta: MSG-SIT-ERR-002"]
        Q -->|Sí| S{"¿Campos mandatorios completos en 3 pestañas?"}
        S -->|No| T["Resaltar campos en rojo: MSG-SIT-ERR-005"]
        S -->|Sí| U["Persistir Registro de Sitio"]
        U --> V["Cerrar Modal y emitir Toast: MSG-SIT-SUC-002"]
        V --> W["Actualizar Grilla con nuevo sitio al inicio"]
        W --> X(["🟢 Fin: Sitio Registrado"])
    end
```

---

## 6. Prototipo y Especificación de Interfaz To-Be

### 6.1 Formulario Modal de 3 Pestañas
* Cabecera con título `CREAR CÓDIGO ÚNICO` y botón de cierre `✕`.
* Barra de navegación por pestañas con indicador de estado (icono de alerta si falta algún campo).
* Botón interactivo `GENERAR NOMBRES` al costado del campo de nombre de estación.
* Pie de página modal fijo con botones: `CANCELAR` y `GUARDAR` (Púrpura corporativo).

---

## 7. Escenarios de Negocio y Casos de Excepción

### 7.1 Escenario Óptimo: Registro Exitoso de Sitio EBC
El gestor abre el modal, ingresa nombre `CIUDAD_BLANCA_1`, selecciona tipo `EBC`, ubica en Arequipa con coordenadas `(-16.3988, -71.5369)`, torre ventisquero de 36m y titulares de la matriz. Pulsa `GUARDAR`. El sistema persiste el sitio, muestra el Toast verde de confirmación y lo posiciona en la grilla principal.

### 7.2 Escenario de Coordenadas Fuera de Límite
El gestor digita por error latitud `12.0463` (hemisferio norte). Al presionar `GUARDAR`, el sistema bloquea la persistencia, marca el control en rojo y emite `MSG-SIT-ERR-002` exigiendo coordenadas nacionales.

### 7.3 Escenario de Omisión en Pestaña Secundaria
El usuario completa la pestaña `Resumen` pero olvida ingresar la altura de torre en la pestaña `Torre`. Al pulsar `GUARDAR`, el sistema no cierra el modal, muestra la advertencia `MSG-SIT-ERR-005` y resalta con un punto rojo la pestaña `Torre`.

---

## 8. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@dominio_sites_inventory @funcional @gestion_codigos_unicos
Característica: Creación manual de Código Único de Sitio desde Formulario

  @smoke @happy_path
  Escenario: Creación manual exitosa completando las tres pestañas
    Dado que el usuario posee el permiso "crear codigo unico"
    Y abre el formulario de creación pulsando "NUEVO"
    Cuando diligencia los datos obligatorios de Resumen, Torre y Propietario
    Y las coordenadas se encuentran dentro del rango de Perú
    Y el nombre de estación no está duplicado
    Y presiona el botón "GUARDAR"
    Entonces el modal se cierra automáticamente
    Y se muestra la notificación Toast "El código unico se ha creado correctamente."
    Y el nuevo sitio se visualiza en la grilla principal

  @negative @nombre_colision
  Escenario: Rechazo de guardado por nombre de estación existente
    Dado que el nombre ingresado ya existe en la base de datos
    Cuando el usuario presiona "GUARDAR"
    Entonces el sistema bloquea el registro con el mensaje "MSG-SIT-ERR-001"

  @validation @coordenadas_mar
  Escenario: Rechazo de coordenadas fuera del territorio peruano
    Dado que el usuario ingresa una coordenada con longitud mayor a -68.5000
    Cuando presiona "GUARDAR"
    Entonces el sistema resalta el campo de longitud y emite "MSG-SIT-ERR-002"
```

---

## 9. Evidencias Visuales As-Is

### Referencias del Proceso de Registro
* `assets/HU-SIT-003-ref01-formulario-resumen.png`: Pestaña 1 Resumen con campos generales y territoriales.
* `assets/HU-SIT-003-ref02-formulario-torre.png`: Pestaña 2 Torre con estructura física y mimetizado.
* `assets/HU-SIT-003-ref03-formulario-propietario.png`: Pestaña 3 Propietario con la matriz de 5 componentes.

---

## 10. Dependencias y Quality Gates Funcionales

### 10.1 Dependencias del Negocio
* **Catálogos Maestros:** Consumo de listas maestras de tipos de estación, medios de transmisión, tipos de torre y UBIGEO nacional.
* **Salida:** El nuevo sitio queda inmediatamente disponible para consultas de detalle (`HU-SIT-004`) y vinculación a obras de despliegue.

### 10.2 Quality Gates de Aceptación Funcional
* [x] Validación transversal de campos obligatorios en las 3 pestañas antes de persistir.
* [x] Validación de límites geográficos de Perú con datum WGS84.
