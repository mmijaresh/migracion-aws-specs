---
id: HU-FIJ-003
title: Configuración de Parámetros de Ingeniería, Complejidad de Diseño y Catálogo de 28 Estaciones
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-016
  - RN-FIJ-021
  - RN-FIJ-027
  - RN-FIJ-028
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Requerimiento y comportamiento funcional especificado por el negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definiciones o acuerdos de integración funcional pendientes por confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-003` ✅ **[Dato Entregado]**
- **Título de la Historia:** Configuración de Parámetros de Ingeniería, Complejidad de Diseño y Catálogo de 28 Estaciones ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** HubLean / Plan de Obras ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> Reportes -> Mantenimiento -> Subproyecto (Fija) -> Modal "Datos del Sub-Proyecto" (Tab 1) ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Parametrizar de forma exhaustiva los atributos de ingeniería de red (tipo de planta, SLA de ejecución, unidad promotora, capa de red, factor de medición, costo unitario base de mano de obra, requerimiento de diseño técnico, nivel de complejidad de ingeniería y catálogo de 28 estaciones con candado de protección para estaciones con órdenes en curso) ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Gobernar de forma precisa las reglas de cotización de ingeniería, la obligatoriedad de expedientes técnicos (KMZ, Postes, CTO, EBC) y evitar la desconfiguración accidental de estaciones que poseen órdenes de compra en ejecución física en campo ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Cada subproyecto atiende una necesidad de ingeniería específica (fibra óptica troncal, verticalización de edificios, planta interna o adecuación de rutas). Para que los motores de cotización y diseño calculen los baremos correctos y exijan los expedientes técnicos pertinentes, el gestor debe parametrizar la naturaleza de red, el factor de medición y las estaciones habilitadas. Si se intenta remover una estación que ya tiene órdenes de compra en curso, el sistema protege la operación bloqueando el cambio.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario hace clic en "Nuevo Subproyecto" o "Editar" en la bandeja principal de subproyectos (`HU-FIJ-001` / `HU-FIJ-002`) y visualiza el Tab 1 del modal de configuración.
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario continúa con la parametrización de banderas operativas (`HU-FIJ-004`), cupos anuales (`HU-FIJ-005`) y circuito de firmas (`HU-FIJ-006`) antes de guardar la configuración.
- **Premisa de Estado Operativo (✅ Entregado):**  
  Todos los catálogos son cerrados y obligatorios, garantizando consistencia técnica en la creación de futuras obras.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Ingeniería del Tab 1: "Datos del Sub-Proyecto"

| Campo en Pantalla | Tipo de Control UI | ¿Obligatorio? | Opciones y Comportamiento Funcional | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :--- |
| **Proyecto** | Select / Dropdown | **Sí** | Lista desplegable con proyectos de red fija activos. Asocia el proyecto padre. | ✅ **[Dato Entregado]** |
| **Subproyecto** | Campo de texto | **Sí** | Nombre formal del subproyecto. Aplica limpieza de espacios (`trim`) y control de caracteres válidos (`RN-FIJ-021`). | ✅ **[Dato Entregado]** |
| **Tipo Planta** | Select cerrado | **Sí** | Opciones: `PLANTA INTERNA`, `PLANTA EXTERNA`. | ✅ **[Dato Entregado]** |
| **Tiempo (SLA)** | Select cerrado | **Sí** | Opciones de plazo de ejecución: `30 days`, `60 days`, `90 days`, `180 days`. | ✅ **[Dato Entregado]** |
| **Promotor** | Select cerrado (10 opciones) | **Sí** | Catálogo cerrado exhaustivo:<br>1. `TECNOLOGÍA`<br>2. `B2B`<br>3. `MAYORISTA`<br>4. `CONCESION`<br>5. `HFC`<br>6. `PLANIFICACION`<br>7. `TRANSPORTE`<br>8. `FITEL`<br>9. `ADMINISTRACION`<br>10. `STC` | ✅ **[Dato Entregado]** |
| **¿Realiza Diseño?** | Interruptor / Switch (SÍ/NO) | **Sí** | - **SÍ:** Activa la obligatoriedad de presentar y validar expedientes técnicos: archivo KMZ georreferenciado, trazo de postes, CTO (Cajas Terminales Ópticas) y EBC (Estaciones Base Celular).<br>- **NO:** El subproyecto opera sin requerimiento de expediente de diseño previo a obra. | ✅ **[Dato Entregado]** |
| **Tipo de Complejidad** | Select cerrado (5 opciones) | **Sí** | Opciones de ingeniería de diseño:<br>`1`: MEDIA<br>`2`: ALTA<br>`3`: SIN DISEÑO<br>`4`: GENÉRICO<br>`5`: BAJA<br>**Comportamiento Funcional:** Asocia automáticamente el paquete de actividades y baremos de diseño correspondientes al nivel seleccionado (`RN-FIJ-028`). | ✅ **[Dato Entregado]** |
| **Capa de Red** | Select cerrado (11 opciones) | **Sí** | Catálogo cerrado de capas de red:<br>`1`: CALIDAD Y ACCESO FIJO<br>`2`: FIJA<br>`3`: MOVIL<br>`4`: OBRA PUBLICA<br>`5`: PLANTA EXTERNA<br>`6`: REDES IP<br>`7`: SISTEMAS<br>`8`: TRANSPORTE<br>`9`: APAGADO<br>`10`: O&M<br>`11`: CALIDAD CORE Y BACKHAUL | ✅ **[Dato Entregado]** |
| **Tipo Factor de Medición** | Select cerrado (6 opciones) | **Sí** | Opciones para cuantificación y cubicación de obra:<br>`1`: UIP (Unidades por piso)<br>`2`: TROBA<br>`3`: CTO<br>`4`: OBRA<br>`5`: DEPARTAMENTO<br>`99`: SIN FACTOR DE MEDICION | ✅ **[Dato Entregado]** |
| **Costo Unitario Mano de Obra (MO)** | Campo numérico monetario | **Sí** | Tarifa base unitaria para el cálculo y valorización automática de actividades de mano de obra. | ✅ **[Dato Entregado]** |
| **Estaciones** | Selector Múltiple (Multiselect con Chips) | **Sí** | Selección de las estaciones habilitadas dentro del catálogo cerrado de **28 estaciones oficiales** (ver tabla 3.2). Sujeto a candado de protección de órdenes activas (`RN-FIJ-027`). | ✅ **[Dato Entregado]** |

### 3.2 Catálogo Exhaustivo de 28 Estaciones

| Nro | Nombre de la Estación | Descripción Funcional del Elemento de Red | Estado / Auditoría |
| :---: | :--- | :--- | :--- |
| **1** | **DISEÑO** | Ingeniería de detalle, planos constructivos y expediente técnico. | ✅ **[Dato Entregado]** |
| **2** | **COAXIAL** | Despliegue de red de distribución y transporte coaxial HFC. | ✅ **[Dato Entregado]** |
| **3** | **OC COAXIAL** | Tramitación de órdenes de compra específicas para coaxial. | ✅ **[Dato Entregado]** |
| **4** | **FUENTE** | Suministro y fuentes de poder para alimentación de red. | ✅ **[Dato Entregado]** |
| **5** | **FO** | Tendido e ingeniería de infraestructura de Fibra Óptica. | ✅ **[Dato Entregado]** |
| **6** | **OC FO** | Tramitación de órdenes de compra específicas para Fibra Óptica. | ✅ **[Dato Entregado]** |
| **7** | **ENERGIA** | Acometidas eléctricas, tableros y respaldo energético. | ✅ **[Dato Entregado]** |
| **8** | **MULTIPAR** | Redes de pares de cobre y distribución tradicional. | ✅ **[Dato Entregado]** |
| **9** | **INST. TROBA** | Instalación física de gabinetes y armarios de troba. | ✅ **[Dato Entregado]** |
| **10** | **INTEGRACION TROBA** | Puesta en servicio e integración de troba a la cabecera. | ✅ **[Dato Entregado]** |
| **11** | **PIN** | Planta Interna (centrales telefónicas y salas de datos). | ✅ **[Dato Entregado]** |
| **12** | **PART. OPTICA** | Partidores y splitters ópticos de distribución FTTH. | ✅ **[Dato Entregado]** |
| **13** | **UM** | Red de Última Milla para acometida hacia el cliente. | ✅ **[Dato Entregado]** |
| **14** | **AT. CLIENTE** | Trabajos de adecuación y atención directa en predio de cliente. | ✅ **[Dato Entregado]** |
| **15** | **FO_ALIM** | Fibra Óptica de Alimentación (red troncal principal). | ✅ **[Dato Entregado]** |
| **16** | **FO_DIST** | Fibra Óptica de Distribución (hacia cajas de dispersión). | ✅ **[Dato Entregado]** |
| **17** | **ODF** | Bastidor y distribuidores generales de fibra óptica (ODF). | ✅ **[Dato Entregado]** |
| **18** | **RETIRO_CABLE** | Desmontaje y retiro de cableado en desuso o reordenamiento. | ✅ **[Dato Entregado]** |
| **19** | **RUTA FO** | Segmentos troncales de ruta de fibra óptica urbana/interurbana. | ✅ **[Dato Entregado]** |
| **20** | **LICENCIA** | Tramitación de permisos municipales y de interferencia vial. **Comportamiento:** Asocia automáticamente el paquete estandarizado de licencias y registro gráfico (`RN-FIJ-028`). | ✅ **[Dato Entregado]** |
| **21** | **ADICIONALES_EXTRA** | Partidas complementarias fuera de estándar de diseño. | ✅ **[Dato Entregado]** |
| **22** | **MANTENIMIENTO** | Actividades de conservación preventiva y reparaciones correctivas. | ✅ **[Dato Entregado]** |
| **23** | **RUTA COAX** | Segmentos troncales de tendido coaxial. | ✅ **[Dato Entregado]** |
| **24** | **TRANSPORTE** | Enlaces de transmisión de alta capacidad (DWDM, IP, SDH). | ✅ **[Dato Entregado]** |
| **25** | **POSTE** | Postería y apoyos estructurales de tendido aéreo. | ✅ **[Dato Entregado]** |
| **26** | **INFRAESTRUCTURA** | Obra civil, canalizaciones, cámaras subterráneas y ductería. | ✅ **[Dato Entregado]** |
| **27** | **SIN TAPA** | Atención prioritaria de cámaras sin tapa por seguridad pública. | ✅ **[Dato Entregado]** |
| **28** | **TAPA DAÑADA** | Reparación y reposición de tapas deterioradas en cámaras. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios autenticados con rol de ingeniería o administración pueden configurar parámetros técnicos. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-010`** | **Hitos Secuenciales Obligatorios de Planta Externa (PEXT)** | Si `Tipo Planta` es Planta Externa y `¿Realiza Diseño?` es SÍ, se exigen los expedientes técnicos georreferenciados (KMZ, Postes, CTO, EBC). | ✅ **[Dato Entregado]** |
| **`RN-FIJ-011`** | **Flujo Directo de Planta Interna (PIN)** | Para subproyectos de Planta Interna, el flujo no exige licencias ni interferencia vial, aplicando atención directa. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-016`** | **Parámetros de Diseño en Cableado de Edificios** | Regula la imputación de partidas estándar de diseño (10001-3 / DC) según la tipología de subproyecto. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-021`** | **Normalización, Sanitización y Validación de Texto** | Limpieza y validación de texto en el nombre del subproyecto. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-027`** | **Candado de Protección en Desvinculación de Estaciones** | Si el usuario desmarca una estación que ya posee órdenes de compra en ejecución, el sistema bloquea la acción emitiendo `MSG-FIJ-027`. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-028`** | **Asignación Automática de Partidas y Kit de Licencias** | La selección del nivel de complejidad y de la estación Licencia vincula automáticamente los paquetes de actividades y baremos correspondientes. | ✅ **[Dato Entregado]** |

---

## 5. Mensajería del Sistema

- **Mensaje de Error (Estación en Uso Bloqueada):** `MSG-FIJ-027`  
  *Texto oficial:* `"No se puede eliminar la estacion '{estacionDesc}', ya que existen obras con más de 1 PO asociada."`
- **Mensaje Informativo (Paquetes de Actividades Asociados):** `MSG-FIJ-028`  
  *Texto oficial:* `"Partidas de complejidad y kit de licencias inyectadas automáticamente en el subproyecto."`

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Ruta de Evidencias:** `04_borradores/HU-FIJ-003/assets/`
- **Descripción de Pantalla:** Pestaña Tab 1 del modal con formulario de configuración técnica, switches y componente de selección múltiple con chips para las 28 estaciones.
- **Auditoría de Brechas:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Definir si el Costo Unitario de Mano de Obra admite valores con hasta 4 decimales o se redondea a 2 decimales estándar.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_subproyectos_fija
Característica: Configuración de Parámetros Técnicos y Matriz de 28 Estaciones Fija

  @smoke @happy_path
  Escenario: Selección y asociación exitosa de estaciones operativas a un subproyecto
    Dado que el gestor edita los parámetros técnicos del subproyecto "Planta Externa FO"
    Cuando selecciona las estaciones "DISEÑO", "FO" y "LICENCIA" de la matriz de 28 estaciones
    Y guarda los cambios
    Entonces el sistema asocia las estaciones seleccionadas y sus kits de partidas

  @validation @negative
  Escenario: Bloqueo de eliminación de estación con POs emitidas
    Dado un subproyecto con la estación "DISEÑO" vinculada a obras con órdenes de compra emitiendo PO
    Cuando el gestor desmarca la estación "DISEÑO" e intenta guardar
    Entonces el sistema bloquea la desvinculación mostrando el mensaje MSG-FIJ-027
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 152 (`HU-FIJ-003`)
- **Jira / Requerimiento:** `REQ-FIJ-003 / HU-FIJ-003`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_subproyectos.md`
