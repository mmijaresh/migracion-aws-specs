---
id: HU-SIT-008
title: "Especificación Funcional: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-049
  - RN-SIT-050
  - RN-SIT-051
  - RN-SIT-052
  - RN-SIT-053
  - RN-SIT-054
  - RN-SIT-055
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-008 -- Especificación Funcional: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, Gestores de Arrendamientos y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Bounded Context:** `gestion_codigos_unicos`  
> **Módulo:** Códigos Únicos > Submódulo Importador Masivo (`/uniquecodes/import-masive`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Contratos, Operaciones, Administrador) autorizados para la gestión masiva de condiciones de arrendamiento, términos contractuales y régimen de propiedad según matriz RBAC. Resto de secciones preservadas íntegramente.

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Las 10 casuísticas contractuales e inmobiliarias](#22-las-10-casuísticas-contractuales-e-inmobiliarias)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Actores, Perfiles y Matriz de Permisos (RBAC)](#3-actores-perfiles-y-matriz-de-permisos-rbac)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
  - [4.1 Diagrama de Flujo de Negocio (Mermaid)](#41-diagrama-de-flujo-de-negocio-mermaid)
  - [4.2 Paso a Paso Detallado en el Asistente en 3 Pasos](#42-paso-a-paso-detallado-en-el-asistente-en-3-pasos)
- [5. Comportamiento Detallado de Interfaz de Usuario (UI/UX)](#5-comportamiento-detallado-de-interfaz-de-usuario-uiux)
  - [5.1 Paso 1: Selector y Descarga de Recursos](#51-paso-1-selector-y-descarga-de-recursos)
  - [5.2 Paso 2: Mapeo y Grilla de Validación](#52-paso-2-mapeo-y-grilla-de-validación)
  - [5.3 Paso 3: Confirmación y Persistencia Parcial](#53-paso-3-confirmación-y-persistencia-parcial)
  - [5.4 Impacto en Grilla Principal (HU-SIT-001) y Ficha Técnica (HU-SIT-002)](#54-impacto-en-grilla-principal-hu-sit-001-y-ficha-técnica-hu-sit-002)
- [6. Matriz de Datos y Estructura de Plantillas por Casuística](#6-matriz-de-datos-y-estructura-de-plantillas-por-casuística)
- [7. Catálogo de Reglas de Negocio Aplicables](#7-catálogo-de-reglas-de-negocio-aplicables)
- [8. Catálogo Oficial de Mensajería y Notificaciones](#8-catálogo-oficial-de-mensajería-y-notificaciones)
- [9. Criterios de Aceptación (Gherkin BDD para QA)](#9-criterios-de-aceptación-gherkin-bdd-para-qa)
- [10. Trazabilidad, Dependencias y Quality Gates](#10-trazabilidad-dependencias-y-quality-gates)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Contratos`, `Operaciones` o `Administrador` autorizado para la gestión masiva de condiciones de arrendamiento, términos contractuales y régimen de propiedad,  
**Quiero** Importar en lote plantillas tabulares (Excel `.xlsx` o `.csv`) para actualizar de forma masiva los acuerdos de arrendamiento, cánones de renta, plazos contractuales, razones sociales de propietarios, régimen de tenencia física y condiciones de ocupación en vía pública de múltiples códigos únicos,  
**Para** Mantener al día la información económica, legal e inmobiliaria de las estaciones celulares, asegurar la correcta imputación de costos de renta, evitar contingencias contractuales por vencimiento inadvertido de plazos forzosos o preavisos de rescisión, y garantizar la trazabilidad inmutable de los convenios inmobiliarios en todo el inventario activo.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
La gestión inmobiliaria de una red nacional de telecomunicaciones involucra miles de acuerdos de arrendamiento y convenios de compartición con propietarios privados, operadores coubicados, empresas torreras corporativas y entidades públicas.

Actualizar estos convenios contrato por contrato a través de la ficha técnica individual genera sobrecostos operativos, retrasos en la regularización masiva de adendas tarifarias y riesgos de contingencias legales por vencimiento inadvertido de plazos forzosos o preavisos de rescisión. El motor de importación masiva resuelve esta problemática implementando las reglas de validación y actualización en lote para las 10 opciones contractuales e inmobiliarias del selector "¿Qué vas a actualizar?".

### 2.2 Las 10 casuísticas contractuales e inmobiliarias

#### A. Casuísticas de Titularidad y Tenencia Física con Renta (Onerosas)
1. **Propietario de infraestructura con renta:** Aplica a contratos celebrados sobre la torre o soporte físico de antenas cuando devenga un canon periódico.
2. **Propietario de piso con renta:** Regula el arrendamiento sobre el suelo o predio raíz privado donde se asienta la estación.
3. **Propietario de piso subarrendamiento con renta:** Modela la figura donde un tercero subarrienda parte del terreno a la operadora a cambio de una renta mensual.
4. **Propietario de espacio adicional con renta:** Gestiona acuerdos para áreas complementarias utilizadas para gabinetes, grupos electrógenos o tendido de escalerillas con canon independiente.

#### B. Casuísticas de Titularidad y Tenencia Física sin Renta (No Onerosas o Cedidas)
5. **Propietario de infraestructura sin renta:** Soporte de antenas cedido por convenio, comodato o infraestructura propia.
6. **Propietario de piso sin renta:** Terrenos comunales, municipales o propios donde no existe pago periódico de alquiler.
7. **Propietario de piso subarrendamiento sin renta:** Subarrendamiento en comodato o por compartición recíproca.
8. **Propietario de espacio adicional sin renta:** Áreas complementarias cedidas sin gravamen económico.

#### C. Casuística de Acceso Físico a la Estación
9. **Propietario de servidumbre de paso:** Regula el derecho de acceso vial o peatonal a través de predios sirvientes contiguos a la estación, permitiendo categorizar si el paso es oneroso (con renta) o gratuito (sin renta).

#### D. Casuística de Términos Contractuales y Régimen Legal Global
10. **Términos contractuales, disolución e instalación en vía pública:** Consolida el plazo formal del contrato de sitio, el régimen de disolución y penalidades por rescisión anticipada, el límite de días para notificación de preaviso, la razón social corporativa del arrendador y el indicador normativo de instalación en vía pública municipal.

### 2.3 Delimitación estricta de alcance
* **Incluido:** Validaciones sintácticas y semánticas de montos, monedas, vigencias de fechas (desde 1990 y fin posterior a inicio), plazos numéricos, razones sociales contra catálogo de empresas homologadas, términos de disolución, afectación en vía pública, filtrado reactivo RBAC en selector, procesamiento tolerante a fallos de registros conformes y bitácora atómica de auditoría.
* **Excluido:** Creación de nuevos códigos únicos (cubierto en formulario manual `HU-SIT-003` o flujo B&S), pago electrónico o transferencias bancarias de renta (orquestadas en SAP/ERP financiero), firma digital de contratos y eliminación material de registros históricos.

---

## 3. Actores, Perfiles y Matriz de Permisos (RBAC)

La ejecución de las opciones de esta historia se rige estrictamente por la matriz oficial de seguridad y roles institucionales (`RN-SIT-055`, `RN-SIT-005`):

| Rol / Perfil RBAC | Casuísticas Habilitadas en Selector | Permisos Asociados | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- |
| **Rol `Operaciones`** | Opciones 1 a 9 (Infraestructura, Piso, Subarrendamientos, Espacios Adicionales y Servidumbres de Paso con y sin renta) | `IMPORTADOR_MASIVO_OPERACIONES`, `EDIT_PROPIETARIOS_RENTA` | Muestra exclusivamente las 9 opciones inmobiliarias de tenencia física en el menú desplegable. La opción 10 queda oculta (denegación silenciosa). |
| **Rol `Contratos`** | Opción 10 ("Términos contractuales, disolución e instalación en vía pública") | `IMPORTADOR_MASIVO_CONTRATOS`, `EDIT_TERMINOS_CONTRACTUALES` | Muestra exclusivamente la opción 10 en el selector. Las opciones 1 a 9 quedan ocultas de la lista desplegable. |
| **Rol `Administrador`** | Las 10 opciones simultáneamente (Control total) | Agregación de claims `Operaciones` y `Contratos` | Muestra las 10 opciones contractuales e inmobiliarias completas en el menú desplegable. |
| **Usuario sin Rol Autorizado** | Ninguna de las opciones contractuales | Ninguno | El selector no incluye opciones contractuales o la opción de navegación queda restringida con denegación silenciosa. Intentos directos vía API responden con error de autorización. |

> ℹ️ **Nota de Seguridad:** Se permite la asignación acumulativa de múltiples roles para un mismo usuario (ej: un analista con perfil `Operaciones` y `Contratos` a la vez dispondrá de las 10 opciones habilitadas). No existen perfiles bypass no autorizados como 'Superadministrador' o 'Soporte Técnico'.

---

## 4. Flujo Operativo y Proceso End-to-End

### 4.1 Diagrama de Flujo de Negocio (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor accede a Importador Masivo"]) --> P1["Paso 1: Selector ¿Qué vas a actualizar?"]
    P1 --> EvalRBAC{"¿Evalúa Roles RBAC del Token?"}
    EvalRBAC -- "Rol Operaciones" --> CargaOps["Muestra Opciones 1 a 9: Infraestructura, Piso, Subarriendo, Espacio y Servidumbre"]
    EvalRBAC -- "Rol Contratos" --> CargaContratos["Muestra Opción 10: Términos Contractuales y Vía Pública"]
    EvalRBAC -- "Ambos Roles / Admin" --> CargaTodo["Muestra las 10 Opciones Habilitadas"]
    
    CargaOps --> DescargaP1["Descargar Plantilla Base / Catálogos Oficiales"]
    CargaContratos --> DescargaP1
    CargaTodo --> DescargaP1

    DescargaP1 --> CargaArchivo["Gestor adjunta archivo .xlsx o .csv y presiona CONTINUAR"]
    CargaArchivo --> ValSintaxis{"¿Archivo válido, no vacío y formato admitido?"}
    ValSintaxis -- "No" --> ErrArchivo["Muestra notificación de error y detiene avance"]
    ValSintaxis -- "Sí" --> P2["Paso 2: Mapeo de Columnas y Grilla de Validación"]

    P2 --> BotonValidar["Gestor presiona VERIFICAR Y VALIDAR"]
    BotonValidar --> ValNegocio["Valida Código Único, Fechas, Montos, Monedas, Catálogos y Vía Pública"]

    ValNegocio --> ClasifFilas{"¿Resultado de cada fila individual?"}
    ClasifFilas -- "Cumple todas las reglas" --> FilaOK["Fila marcada con badge OK"]
    ClasifFilas -- "Presenta inconsistencias" --> FilaERR["Fila marcada con badge ERROR y detalle de Observación"]

    FilaOK --> P3["Paso 3: Confirmación y Persistencia Parcial Segura"]
    FilaERR --> P3

    P3 --> BotonConfirmar["Gestor pulsa CONFIRMAR Y COMENZAR IMPORTACIÓN"]
    BotonConfirmar --> ModalConf{"¿Confirma modal con total de registros válidos?"}
    ModalConf -- "Cancelar" --> P3
    ModalConf -- "Aceptar" --> Persistencia["Persiste exclusivamente filas OK en base de datos"]

    Persistencia --> Auditoria["Inserta traza inmutable en bitácora con origen IMPORTACIÓN MASIVA"]
    Auditoria --> Fin(["🔴 Fin: Emite toast de éxito y habilita EXPORTAR informe"])
```

### 4.2 Paso a Paso Detallado en el Asistente en 3 Pasos

1. **Paso 1 ("Importar archivo"):**
   - El sistema analiza los roles del usuario e inyecta dinámicamente en el menú "¿Qué vas a actualizar?" solo las opciones permitidas.
   - El usuario escoge la modalidad requerida y hace clic en **"DESCARGAR PLANTILLA BASE"** para obtener el archivo con las cabeceras predefinidas. Opcionalmente pulsa **"DESCARGAR CATALOGOS"** para visualizar el listado homologado de razones sociales, monedas, clasificaciones y tipos de plazo.
   - Completa su información localmente, selecciona el archivo resultante (hasta 1 MB o 15,000 registros) y presiona **"CONTINUAR"**.
   - El sistema procesa la estructura inicial, despliega el toast informativo *"Archivo procesado."* (`MSG-SIT-INF-005`) y avanza al Paso 2.

2. **Paso 2 ("Verificar y validar"):**
   - Se muestra la sección interactiva de mapeo de columnas con botón de deselección rápida (`x`). El campo `Código Único` permanece fijo y mandatorio.
   - El usuario pulsa **"VERIFICAR Y VALIDAR"**, activando el motor de reglas de negocio en lote:
     * Verifica que cada `Código Único` exista en el inventario activo de sitios y no pertenezca al flujo no formalizado de B&S (`RN-SIT-032`).
     * En esquemas con renta: comprueba que el monto sea un valor decimal mayor a cero (`RN-SIT-050`, `MSG-SIT-ERR-042`) y que la divisa sea `PEN` o `USD` (`RN-SIT-050`, `MSG-SIT-ERR-043`).
     * En esquemas con vigencia: valida que las fechas sean posteriores al `01/01/1990` (`RN-SIT-049`, `MSG-SIT-ERR-045`) y que la fecha de fin sea cronológicamente mayor a la fecha de inicio (`RN-SIT-049`, `MSG-SIT-ERR-044`).
     * Comprueba plazos en años y preavisos en días como enteros positivos (`RN-SIT-051`).
     * Valida razones sociales contra el catálogo oficial de arrendadores corporativos (`RN-SIT-052`, `MSG-SIT-ERR-046`) y clasificaciones jurídicas autorizadas (`RN-SIT-052`, `MSG-SIT-ERR-048`).
     * Valida congruencia entre tipo de adquisición y disolución contractual (`RN-SIT-053`, `MSG-SIT-ERR-047`).
     * Verifica condiciones de instalación en vía pública bajo dominio municipal (`RN-SIT-054`).
   - El sistema actualiza el badge resumen *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`) y llena la grilla de validación con badges semánticos `OK` o `ERROR`.
   - Si existen errores, el usuario puede presionar **"EXPORTAR"** para descargar la lista de observaciones y subsanarlas localmente.

3. **Paso 3 ("Confirmar e iniciar importación"):**
   - El usuario pulsa el botón primario **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**.
   - El sistema interrumpe el flujo y abre el diálogo modal `MSG-SIT-CNF-002`, señalando la cantidad exacta de registros válidos que serán procesados.
   - Tras la aceptación del gestor, el motor persiste de manera transaccional e independiente **únicamente los registros conformes (`OK`)**, ignorando las filas con error (`RN-SIT-035`).
   - Por cada fila actualizada, se genera de manera atómica una entrada en la bitácora histórica de auditoría bajo el canal `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`, `RN-SIT-031`).
   - Las filas exitosas actualizan su badge a verde `ACTUALIZADO CORRECTAMENTE`, se notifica el toast de confirmación `MSG-SIT-SUC-003` y se habilita el botón **"EXPORTAR"** para obtener el comprobante de ejecución.

---

## 5. Comportamiento Detallado de Interfaz de Usuario (UI/UX)

### 5.1 Paso 1: Selector y Descarga de Recursos
* **Selector "¿Qué vas a actualizar?":** Dropdown reactivo estilizado con búsqueda de texto integrada.
* **Botón "DESCARGAR PLANTILLA BASE":** Botón secundario con icono de hoja de cálculo que entrega el archivo `.xlsx` estructurado según la opción seleccionada.
* **Botón "DESCARGAR CATALOGOS":** Botón secundario que descarga un libro Excel con pestañas independientes para empresas arrendadoras homologadas, monedas autorizadas, clasificaciones jurídicas y tipos de disolución contractual.
* **Zona de Carga (Drag & Drop):** Componente de carga que admite arrastre o selección tradicional de archivos `.xlsx` y `.csv`.

### 5.2 Paso 2: Mapeo y Grilla de Validación
* **Mapeo Dinámico de Columnas:** Panel con selectores por columna que mapean los encabezados del archivo con los atributos de negocio. Incluye icono de cruz (`x`) para remover atributos opcionales.
* **Botón "VERIFICAR Y VALIDAR":** Botón de acción con spinner animado durante la evaluación del archivo.
* **Badge Cantidad de Errores:** Indicador semántico de advertencia en color rojo o ámbar.
* **Tabla de Resultados:** Grilla con paginación local (10, 25, 50 registros por página), búsqueda rápida en memoria y filtros por estado (`Todos`, `Solo OK`, `Solo Errores`).

### 5.3 Paso 3: Confirmación y Persistencia Parcial
* **Modal de Confirmación (`MSG-SIT-CNF-002`):** Cuadro de diálogo modal centrado con texto informativo del número de registros a actualizar y botones "Cancelar" y "Confirmar".
* **Grilla con Estados Finales:** Las filas con `OK` transicionan a badge verde `ACTUALIZADO CORRECTAMENTE`. Las filas con error permanecen en `ERROR` con su observación.
* **Botón "EXPORTAR" Final:** Permite descargar el informe de ejecución consolidado con estampas de tiempo de persistencia.

### 5.4 Impacto en Grilla Principal (HU-SIT-001) y Ficha Técnica (HU-SIT-002)
1. **Grilla Principal de Códigos Únicos (`HU-SIT-001`):**
   - Actualiza de forma inmediata las columnas *Propietario / Arrendador* y *Tipo de Adquisición*.
2. **Ficha Técnica de Detalle (`HU-SIT-002`):**
   - En la pestaña **"Infraestructura y Contratos" / "Propietarios y Renta"**, los fieldsets *Infraestructura*, *Piso / Terreno*, *Subarrendamientos*, *Espacios Adicionales*, *Servidumbre de Paso* y *Términos Contractuales* reflejan con precisión los valores, montos, vigencias y regímenes de vía pública modificados.
3. **Visor de Log de Auditoría ("Ver Log de Código"):**
   - Despliega en orden cronológico la modificación con fecha, hora, usuario en sesión, etiqueta `"IMPORTACIÓN MASIVA"` y la comparativa de valores anteriores versus valores nuevos para cada campo afectado.

---

## 6. Matriz de Datos y Estructura de Plantillas por Casuística

### 6.1 Esquema Común: Modalidades "Con Renta"
*Aplica a:* Propietario de infraestructura con renta, Propietario de piso con renta, Propietario de piso subarrendamiento con renta, y Propietario de espacio adicional con renta.

| Columna en Plantilla | Tipo de Dato | Obligatorio | Validaciones de Negocio | Regla Asociada | Mensaje de Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Existencia en inventario activo y exclusión de BYS. | `RN-SIT-032` | `MSG-SIT-ERR-041` / `014` |
| `Tipo de Adquisición` | Catálogo | **Sí** | Catálogo oficial: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social / Arrendador` | Catálogo | **Sí** | Coincidencia exacta con catálogo de empresas homologadas. | `RN-SIT-052` | `MSG-SIT-ERR-046` |
| `Clasificación del Tercero` | Catálogo | **Sí** | `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. | `RN-SIT-052` | `MSG-SIT-ERR-048` |
| `Nombres y Apellidos Titular` | Texto libre | No | Opcional (hasta 150 caracteres). | `RN-SIT-034` | N/A |
| `Monto de Renta` | Decimal | **Sí** | Valor estrictamente mayor a cero ($\text{Monto} > 0.00$). | `RN-SIT-050` | `MSG-SIT-ERR-042` |
| `Tipo de Moneda` | Catálogo | **Sí** | Divisa oficial permitida: `PEN` o `USD`. | `RN-SIT-050` | `MSG-SIT-ERR-043` |
| `Fecha Inicio Contrato` | Fecha (`DD/MM/YYYY`) | **Sí** | Formato de fecha válido $\ge 01/01/1990$. | `RN-SIT-049` | `MSG-SIT-ERR-045` |
| `Fecha Fin Contrato` | Fecha (`DD/MM/YYYY`) | **Sí** | Formato válido $\ge 1990$ y estrictamente posterior a Inicio. | `RN-SIT-049` | `MSG-SIT-ERR-044` / `045` |
| `Tipo de Plazo / Disolución` | Catálogo | **Sí** | `Plazo forzoso`, `Plazo no forzoso`, con o sin penalidad. | `RN-SIT-053` | `MSG-SIT-ERR-047` |
| `Plazo de Contrato (Años)` | Entero | No | Entero mayor o igual a cero ($\ge 0$). | `RN-SIT-051` | `MSG-SIT-ERR-015` |
| `Límite de Días / Preaviso` | Entero | No | Entero mayor o igual a cero ($\ge 0$). | `RN-SIT-051` | `MSG-SIT-ERR-015` |

### 6.2 Esquema Común: Modalidades "Sin Renta"
*Aplica a:* Propietario de infraestructura sin renta, Propietario de piso sin renta, Propietario de piso subarrendamiento sin renta, y Propietario de espacio adicional sin renta.

| Columna en Plantilla | Tipo de Dato | Obligatorio | Validaciones de Negocio | Regla Asociada | Mensaje de Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Existencia en inventario activo. | `RN-SIT-032` | `MSG-SIT-ERR-041` |
| `Tipo de Adquisición` | Catálogo | **Sí** | Catálogo oficial. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social / Titular` | Texto | **Sí** | Nombre de entidad o titular cedente. | `RN-SIT-034` | `MSG-SIT-ERR-016` |
| `Tipo de Plazo` | Catálogo | No | Modalidad de permanencia o comodato. | `RN-SIT-053` | `MSG-SIT-ERR-047` |

### 6.3 Casuística: "Propietario de Servidumbre de Paso"
| Columna en Plantilla | Tipo de Dato | Obligatorio | Validaciones de Negocio | Regla Asociada | Mensaje de Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Existencia en inventario activo. | `RN-SIT-032` | `MSG-SIT-ERR-041` |
| `Tipo de Adquisición` | Catálogo | **Sí** | Catálogo oficial de adquisición. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social Titular de Paso` | Texto | **Sí** | Titular del predio sirviente otorgante. | `RN-SIT-034` | `MSG-SIT-ERR-016` |
| `Condición de Renta` | Texto categórico | **Sí** | `Con Renta` o `Sin Renta`. | `RN-SIT-050` | `MSG-SIT-ERR-015` |
| `Monto de Renta` | Decimal | Condicional | Obligatorio y mayor a cero si es `Con Renta`. | `RN-SIT-050` | `MSG-SIT-ERR-042` |
| `Tipo de Moneda` | Catálogo | Condicional | Obligatorio (`PEN` o `USD`) si es `Con Renta`. | `RN-SIT-050` | `MSG-SIT-ERR-043` |

### 6.4 Casuística: "Términos Contractuales, Disolución e Instalación en Vía Pública"
| Columna en Plantilla | Tipo de Dato | Obligatorio | Validaciones de Negocio | Regla Asociada | Mensaje de Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Existencia en inventario activo. | `RN-SIT-032` | `MSG-SIT-ERR-041` |
| `Fecha Fin de Contrato` | Fecha (`DD/MM/YYYY`) | **Sí** | Fecha válida $\ge 01/01/1990$. | `RN-SIT-049` | `MSG-SIT-ERR-045` |
| `Disolución Contractual` | Catálogo | **Sí** | Catálogo oficial de disolución. | `RN-SIT-053` | `MSG-SIT-ERR-047` |
| `Indicativo de Renta Global` | Texto | **Sí** | `Con renta` o `Sin renta`. | `RN-SIT-050` | `MSG-SIT-ERR-015` |
| `Tipo de Adquisición` | Catálogo | **Sí** | Modalidad formal de incorporación. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social` | Catálogo | **Sí** | Catálogo de empresas homologadas. | `RN-SIT-052` | `MSG-SIT-ERR-046` |
| `Clasificación del Tercero` | Catálogo | **Sí** | Catálogo oficial de clasificación. | `RN-SIT-052` | `MSG-SIT-ERR-048` |
| `Instalación en Vía Pública` | Texto | **Sí** | `Sí` o `No`. Si es `Sí`, impone dominio público. | `RN-SIT-054` | `MSG-SIT-ERR-015` |

---

## 7. Catálogo de Reglas de Negocio Aplicables

| Identificador | Título Canónico | Tipo | Resumen del Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-049`** | Integridad Cronológica de Fechas Contractuales y Vigencia | Temporal | Formato `DD/MM/YYYY`. Límite inferior `01/01/1990` (`MSG-SIT-ERR-045`). Fecha Fin estrictamente mayor a Fecha Inicio (`MSG-SIT-ERR-044`). |
| **`RN-SIT-050`** | Coherencia Económica en Modalidades de Arrendamiento con Renta | Financiero | En "Con Renta", Monto $> 0.00$ obligatorio (`MSG-SIT-ERR-042`) y Moneda `PEN` o `USD` obligatoria (`MSG-SIT-ERR-043`). En "Sin Renta", no exige monto ni divisa. |
| **`RN-SIT-051`** | Consistencia Numérica en Plazos Contractuales y Días de Preaviso | Numérico | Plazo en Años $\ge 0$ entero y Preaviso en Días $\ge 0$ entero. |
| **`RN-SIT-052`** | Validación contra Catálogos Homologados de Arrendadores y Terceros | Integridad | Razón social debe coincidir exactamente con catálogo oficial de empresas homologadas (`MSG-SIT-ERR-046`). Clasificación de Tercero en catálogo oficial (`MSG-SIT-ERR-048`). |
| **`RN-SIT-053`** | Coherencia entre Tipo de Adquisición y Condiciones de Disolución | Contractual | Tipo de plazo en catálogo oficial (`MSG-SIT-ERR-047`). Si `Tipo de Adquisición = Propio`, no se admiten términos de penalidad por rescisión a terceros. |
| **`RN-SIT-054`** | Restricción Inmobiliaria por Instalación en Vía Pública y Dominio Público | Legal / MTC | Si `Instalación en Vía Pública = 'Sí'`, el régimen de piso es de dominio público y no admite cánones de arrendamiento privado sobre el predio. |
| **`RN-SIT-055`** | Segregación de Perfiles y Roles RBAC para Gestión Contractual | Seguridad | `Contratos` restringido a Términos Contractuales y Vía Pública. `Operaciones` autorizado para titulares y componentes físicos con/sin renta. Denegación reactiva en selector. |
| **`RN-SIT-032`** | Existencia de Código Único y Exclusión BYS | Referencial | El código debe existir en inventario activo y no pertenecer a BYS (`MSG-SIT-ERR-041`, `MSG-SIT-ERR-014`). |
| **`RN-SIT-033`** | Validación Estricta contra Catálogos Maestros Oficiales | Catálogo | Valores categóricos deben coincidir exactamente con los catálogos descargables (`MSG-SIT-ERR-015`). |
| **`RN-SIT-034`** | Obligatoriedad de Identificadores y Atributos Mandatorios | Estructural | Identificadores y atributos clave no pueden estar vacíos (`MSG-SIT-ERR-016`). |
| **`RN-SIT-035`** | Procesamiento Parcial Seguro y Tolerancia a Fallos en Lote | Resiliencia | En el Paso 3 solo se persisten filas con estado previo `OK`. Las filas con `ERROR` se omiten sin abortar el lote. |
| **`RN-SIT-036`** | Auditoría Integral y Trazabilidad Histórica de Importación Masiva | Auditoría | Inserción atómica en bitácora histórica bajo el canal `"IMPORTACIÓN MASIVA"`. Falla de log genera rollback (`MSG-SIT-ERR-013`). |

---

## 8. Catálogo Oficial de Mensajería y Notificaciones

### 8.1 Mensajes de Éxito e Informativos
* **`MSG-SIT-SUC-003`:** *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
* **`MSG-SIT-INF-005`:** *"Archivo procesado."*
* **`MSG-SIT-INF-006`:** *"Tabla de resultados: Cantidad de errores: {total_errores}."*

### 8.2 Mensajes de Confirmación Modal
* **`MSG-SIT-CNF-002`:** *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*

### 8.3 Mensajes de Error Específicos
* **`MSG-SIT-ERR-041`:** *"El código único no existe en el inventario activo de sitios."*
* **`MSG-SIT-ERR-042`:** *"Monto de renta inválido: Para contratos con renta, el monto debe ser un valor numérico mayor a cero."*
* **`MSG-SIT-ERR-043`:** *"Moneda requerida: Debe seleccionar un tipo de moneda válido (PEN o USD) para contratos con renta."*
* **`MSG-SIT-ERR-044`:** *"Inconsistencia de fechas: La fecha de fin de contrato debe ser posterior a la fecha de inicio de contrato."*
* **`MSG-SIT-ERR-045`:** *"Fecha inválida: El formato de fecha debe ser DD/MM/YYYY y no puede ser anterior al año 1990."*
* **`MSG-SIT-ERR-046`:** *"Razón social no encontrada: El arrendador ingresado no coincide con el catálogo oficial de empresas homologadas."*
* **`MSG-SIT-ERR-047`:** *"Disolución contractual inválida: El tipo de plazo seleccionado no pertenece al catálogo autorizado."*
* **`MSG-SIT-ERR-048`:** *"Clasificación de tercero no permitida: Debe seleccionar una categoría válida (Persona Natural, Persona Jurídica, Comunidad, etc.)."*
* **`MSG-SIT-ERR-049`:** *"No se pudo procesar la solicitud: El sitio seleccionado no permite actualización masiva en este estado operativo."*
* **`MSG-SIT-ERR-013`:** *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*
* **`MSG-SIT-ERR-014`:** *"No se pudo procesar ya que no existe o pertenece a BYS."*
* **`MSG-SIT-ERR-015`:** *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*
* **`MSG-SIT-ERR-016`:** *"{nombre_columna} - Este campo es obligatorio."*
* **`MSG-SIT-ERR-017`:** *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*
* **`MSG-SIT-ERR-018`:** *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*

---

## 9. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

  Background:
    Given un usuario autenticado en la plataforma Sites Inventory
    And se ubica en el módulo "/uniquecodes/import-masive" en el Paso 1 ("Importar archivo")

  @HU-SIT-008 @smoke @happy_path
  Scenario: Actualización masiva exitosa de propietarios de infraestructura con renta
    Given el usuario posee el Rol "Operaciones"
    When despliega el selector "¿Qué vas a actualizar?" y selecciona "Propietario de infraestructura con renta"
    And carga un archivo ".xlsx" con 30 sitios con razones sociales homologadas, montos positivos y monedas válidas
    And presiona "CONTINUAR" y luego "VERIFICAR Y VALIDAR" en el Paso 2
    Then el sistema valida la existencia en inventario activo (RN-SIT-032)
    And valida coherencia económica con montos mayores a cero y monedas PEN/USD (RN-SIT-050)
    And valida que la fecha de fin sea estrictamente mayor a la fecha de inicio (RN-SIT-049)
    And la grilla muestra los 30 registros con badge "OK"
    When el usuario pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN" en el Paso 3 y acepta el modal MSG-SIT-CNF-002
    Then los 30 sitios persisten sus datos contractuales en base de datos
    And cada sitio registra su traza en la bitácora histórica bajo el canal "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se notifica el toast de éxito MSG-SIT-SUC-003

  @HU-SIT-008 @rbac @denegacion_silenciosa
  Scenario: Filtrado reactivo en selector por rol insuficiente
    Given el usuario posee únicamente el Rol "Operaciones" (sin Rol "Contratos")
    When despliega la lista del selector "¿Qué vas a actualizar?" en el Paso 1
    Then la opción "Términos contractuales, disolución e instalación en vía pública" NO aparece en el menú desplegable (RN-SIT-055)
    And las 9 opciones de propietarios y tenencia física de "Operaciones" se muestran disponibles

  @HU-SIT-008 @validation @negative
  Scenario: Rechazo de fila con monto de renta igual a cero en esquema con renta
    Given el usuario con Rol "Operaciones" procesa la plantilla "Propietario de piso con renta"
    When el archivo contiene una fila con monto de renta "0.00" para el sitio "LI00010"
    And se ejecuta la validación en el Paso 2
    Then la fila es clasificada con estado "ERROR"
    And la columna Observación detalla MSG-SIT-ERR-042: "Monto de renta inválido: Para contratos con renta, el monto debe ser un valor numérico mayor a cero."

  @HU-SIT-008 @validation @negative
  Scenario: Rechazo de fila con fecha de fin anterior a fecha de inicio
    Given el usuario carga una fila con fecha de inicio "15/05/2026" y fecha de fin "10/01/2025"
    When se ejecuta la validación en el Paso 2
    Then la fila se marca con estado "ERROR"
    And la columna Observación muestra MSG-SIT-ERR-044: "Inconsistencia de fechas: La fecha de fin de contrato debe ser posterior a la fecha de inicio de contrato."

  @HU-SIT-008 @validation @negative
  Scenario: Rechazo por razón social no homologada en catálogo corporativo
    Given el archivo contiene en la columna Razón Social el texto "Torrero Pirata S.A.C." no registrado en el maestro
    When se valida el archivo en el Paso 2
    Then la fila se clasifica como "ERROR"
    And se detalla el mensaje MSG-SIT-ERR-046: "Razón social no encontrada: El arrendador ingresado no coincide con el catálogo oficial de empresas homologadas."

  @HU-SIT-008 @via_publica @legal
  Scenario: Actualización masiva de términos contractuales e instalación en vía pública
    Given un usuario con Rol "Contratos" selecciona "Términos contractuales, disolución e instalación en vía pública"
    When carga un archivo con 15 sitios marcando "Instalación en Vía Pública" = "Sí" y régimen de dominio público
    And confirma la importación en el Paso 3
    Then los 15 sitios se actualizan como estaciones emplazadas en vía pública (RN-SIT-054)
    And se emite el evento Kafka "ImportacionMasivaContratosCompletadaEvent"
```

---

## 10. Trazabilidad, Dependencias y Quality Gates

### 10.1 Trazabilidad de Requerimientos
* **Historia Madre:** `HL-SIT-001` (Gestión Maestra de Sitios e Infraestructura Celular)
* **Motor Base de Importación:** `HU-SIT-005` (Motor de Importación y Actualización Masiva en 3 Pasos)
* **Historias Relacionadas:**
  - `HU-SIT-001`: Listado y búsqueda de Códigos Únicos.
  - `HU-SIT-002`: Ficha técnica de detalle (pestaña Propietarios y Renta).
  - `HU-SIT-006`: Actualización masiva de estados y operatividad.
  - `HU-SIT-007`: Actualización masiva de ubicación geográfica y penitenciarios.

### 10.2 Quality Gates (Definition of Ready - DoR Funcional)
- [x] Reglas de negocio catalogadas unívocamente (`RN-SIT-049` a `RN-SIT-055`, `RN-SIT-031` a `RN-SIT-036`).
- [x] Mensajes literales del catálogo oficial mapeados exhaustivamente (`MSG-SIT-ERR-041` a `049`, etc.).
- [x] Matriz de permisos RBAC delimitada con denegación silenciosa en frontend.
- [x] Criterios de aceptación expresados en sintaxis BDD Gherkin para automatización QA.
- [x] Evidencias visuales de pantallas As-Is referenciadas en el directorio local de assets.
