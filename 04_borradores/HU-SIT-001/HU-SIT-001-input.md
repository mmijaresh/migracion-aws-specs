---
id: HU-SIT-001
title: Consulta y Listado de Códigos Únicos
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
  - empresas
prerequisites:
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-005
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `Sites Inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-08  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en la descripción funcional o verificada en la evidencia visual.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Puntos funcionales que el equipo de negocio debe validar o precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-001`  
- **Título de la Historia:** Consulta y Listado de Códigos Únicos en Inventario de Sitios.  
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras.  
- **Módulo Funcional:** Códigos Únicos (`Inicio / Código Unicos`).  
- **Rol de Usuario (Como):** Usuario autenticado con rol `Operaciones`, `Administrador`, `Implementador` o `Contratista (EECC)` que cuente con la capacidad oficial `"Visualizar Codigo Unico"` (con segregación de visibilidad por titularidad según `RN-SIT-005`).  
- **Acción / Necesidad (Quiero):** Consultar y filtrar el inventario de sitios y estaciones de telecomunicaciones mediante criterios operativos y administrativos.  
- **Valor / Beneficio (Para):** Conocer la situación de los sitios de infraestructura, verificar su operatividad y consultar los datos necesarios para la planificación de obras e intervenciones.  

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto del negocio (✅ Entregado):**  
  Esta pantalla es la puerta de entrada operativa del inventario. Centraliza el universo de estaciones de telecomunicaciones identificadas por un código único nacional, permitiendo supervisar su condición administrativa, estado físico y avances de alta.
- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma con sus credenciales.  
  2. Selecciona el dominio **"Sites Inventory"**.  
  3. En el menú lateral izquierdo desplegable, hace clic en la opción principal **"CÓDIGO UNICOS"**, accediendo a la consulta consolidada.
- **Paso posterior en la operación (✅ Entregado):**  
  Las opciones del menú `Acción (⋮)` como "Ver Detalle" y "Ver Log de Código" se visualizan con el permiso "Visualizar Codigo Unico". Para opciones adicionales se requiere permisos en específico.
- **Premisa de Confidencialidad y Alcance Operativo (✅ Entregado):**  
  La visibilidad del inventario está condicionada por la relación contractual y el rol asignado al usuario (ver regla `RN-SIT-001`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Filtros de Búsqueda

El panel cuenta con dos modalidades de visualización mediante el botón **`: MÁS`**:
1. **Vista Compacta (Inicial):** Presenta los filtros rápidos `Códigos únicos`, `Nombre estacion` y los botones principales de acción.
2. **Vista Completa:** Expande los filtros detallados para búsquedas combinadas.

| Control / Filtro | Tipo de Control | Comportamiento en Pantalla | Estado / Definición |
| :--- | :--- | :--- | :--- |
| **Códigos únicos** | Campo con lista desplegable | Permite seleccionar o buscar códigos de sitio (ej: `PI00900`, `AR00864`). | ✅ La lista desplegable permite seleccionar más de un código único a la vez. |
| **Nombre estacion** | Campo de texto libre | Permite buscar por coincidencia en el nombre de la estación (ej: `LA_TORRE_REEM`). | ✅ La longitud mínima recomendada para las búsquedas es de la primera palabra antes del primer "_". |
| **Tipo de estacion** | Lista desplegable | Catálogo: `EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`. | ✅ *Dato entregado.* |
| **Fecha Tráfico** | Selector de fecha | Permite acotar por la fecha en que el sitio comenzó a cursar tráfico. | ✅ *Dato entregado.* |
| **Fecha Tráfico (Nulos)**| Casilla de verificación | Al marcarse, busca sitios que no tengan fecha de tráfico registrada y bloquea el selector de fecha. | ✅ *Verificado en captura.* |
| **Renta** | Lista desplegable | Permite filtrar por condición o tipo de arrendamiento del predio/sitio. | ✅ Catálogo: `Con renta[infra]`, `Con renta[piso]`, `Sin renta[infra]` y `Sin renta[piso]`. |
| **Estado Sitio** | Lista desplegable | Filtro por condición administrativa del sitio. | ✅ Estado global es Activo o Inactivo. |
| **Operatividad Sitio** | Lista desplegable | Filtro por condición técnica (`OPERATIVO`, `INOPERATIVO`). | ✅ *Dato entregado.* |
| **Disolución contractual**| Lista desplegable | Filtro por motivo o situación de disolución de contrato del sitio. | ✅ Catálogo oficial de causales: `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`. |
| **Propietario servicio** | Lista desplegable | Entidad propietaria del servicio (ej: `TDP`, terceros). | ✅ *Dato entregado.* |
| **Fecha P.E.S** | Selector de fecha | Permite acotar por la fecha de Puesta En Servicio. | ✅ *Dato entregado.* |
| **Fecha P.E.S (Nulos)** | Casilla de verificación | Al marcarse, busca sitios que no tengan fecha de P.E.S registrada y bloquea el selector de fecha. | ✅ *Verificado en captura.* |

### 3.2 Acciones de Cabecera

| Botón | Acción Funcional |
| :--- | :--- |
| **`: MÁS`** | Alterna entre la vista compacta y la vista completa de filtros. ✅ |
| **`FILTRAR`** | Ejecuta la búsqueda con los criterios seleccionados y muestra los resultados desde la primera página. ✅ |
| **`NUEVO`** | Permite iniciar el registro de un nuevo sitio (🚫 *Fuera de alcance en esta historia*). |
| **`EXCEL`** | Descarga la lista de registros resultantes en una planilla de cálculo Excel. ✅ |
| **`...` (Más opciones)**| Despliega la opción para descargar la lista en formato CSV. ✅ |

---

### 3.3 Grilla de Resultados

| Columna | Información mostrada | Ejemplo visual |
| :--- | :--- | :--- |
| **Acción** | Menú contextual por fila (`⋮`) para acceder a opciones específicas del sitio(Ver Detalle, Ver Celdas, Ver Fichas Técnicas, Editar Código, Ver Log de Código). | Icono vertical |
| **Código Unicos** | Código identificador oficial del sitio en la red. Cuenta con icono informativo de ayuda. | `PI00900`, `AR00863` |
| **Tipo de estación** | Tipología de la estación de infraestructura. | `EBC`, `HBTS` |
| **Nombre de Estación**| Nombre asignado al sitio. | `LA_TORRE
.`, `OCONA_REEM` |
| **Estado global** | Situación administrativa general del sitio. Indicador en color. | `ACTIVO` (Verde) / `INACTIVO` (Rojo) |
| **Operatividad global**| Situación técnica/operativa del sitio. Indicador en color. | `OPERATIVO` (Verde) / `INOPERATIVO` (Rojo)|
| **Estado Req. Alta** | Estado del requerimiento o proceso de incorporación del sitio al inventario. | `en-proceso-bs`, `por-asignar`, `finalizado-implementacion` |

### 3.4 Paginación y Comportamiento de Lista
- **Presentación:** La tabla muestra los resultados organizados en bloques de 10 registros por vista. ✅
- **Navegación:** Dispone de controles para avanzar (`→`), retroceder (`←`) e indica la página actual frente al total de páginas y el número total de sitios encontrados (ejemplo: *17,898 registros / 1,790 páginas*). ✅

---

> 🚫 **Fuera de Alcance para esta HU:**  
> - El proceso de creación o alta de nuevos sitios (botón `NUEVO`).  
> - La modificación de datos de las estaciones o cambio de sus estados desde la grilla.  
> - Procesos de baja o desmontaje de sitios.  
> - Acciones individuales desplegadas en el menú `Acción (⋮)`.

---

## 4. Reglas de Negocio Aplicables

| Código | Contexto de Aplicación en esta Pantalla | Observaciones / Dudas |
| :--- | :--- | :--- |
| **`RN-SIT-005`** | Condiciona el universo de sitios devueltos según la empresa del usuario logueado. | ✅ Vigente |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Alineado con el catálogo oficial `01_glosario/dominios/sites_inventory.md`)*

- **Sin Resultados:** `MSG-INF-SIT-001`
- **Error Inesperado en Consulta:** `MSG-ERR-SIT-001`  
- **Aviso de Descarga en Proceso:** `MSG-INF-SIT-002`  

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Pantalla Principal con Filtros Expandidos
* **Archivo local:** `assets/consulta_codigos_unicos_expandido.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Verificado):** Formulario con panel completo de filtros desplegado mediante `: MÁS`, grilla de 10 registros con indicadores semánticos de estado/operatividad y barra de paginación.

### Referencia Visual 02: Pantalla Principal con Filtros Colapsados
* **Archivo local:** `assets/consulta_codigos_unicos_colapsado.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Verificado):** Vista inicial simplificada que contiene únicamente los filtros principales de código y nombre de estación.

### Referencia Visual 03: Pantalla Principal con Menu Acciones
* **Archivo local:** `assets/consulta_codigos_unicos_acciones_por_sitio.png`  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Verificado):** Menu con las opciones de la columna `Acción` que es para cada sitio en la tabla.

---

## 7. Referencias Documentales y Trazabilidad

- **Módulo Legacy:** Sites Inventory — Códigos Únicos.
- **Ruta de Acceso:** `Inicio / Código Unicos`
- **Trazabilidad Funcional:** Proceso Core de Inventario de Red y Estaciones Base.