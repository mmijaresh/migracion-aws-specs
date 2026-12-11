---
id: HU-SIT-008
title: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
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
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-17  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador o verificada en la evidencia técnica de pantalla y controlador legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-008`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001` a `HU-SIT-007`).*
- **Título de la Historia:** Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios  
  *(✅ Título formal homologado según alcance operativo).*
- **Epic:** Operaciones Masivas y Actualización en Lote de Códigos Únicos  
  *(✅ Módulo macro de administración y regularización masiva de inventario).*
- **Dominio:** `sites_inventory`  
  *(✅ Bounded context de gestión y control de inventario de infraestructura pasiva y activa).*
- **Bounded Context:** `gestion_codigos_unicos`  
  *(✅ Subdominio de gestión del catálogo maestro de códigos únicos e inventario de sitios).*
- **Sistema Origen (Legacy):** Sites Inventory.  
  *(✅ Identificado en el controlador backend y en las pantallas operativas).*
- **Módulo Funcional:** Códigos Únicos > Submódulo "IMPORTADOR MASIVO" (Gestión Contractual e Inmobiliaria en Lote sobre el Motor Base `HU-SIT-005`).  
  *(✅ Módulo verificado en la estructura de navegación y arquitectura de componentes).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Contratos`, `Operaciones` o `Administrador` autorizado para la gestión masiva de condiciones de arrendamiento, términos contractuales y régimen de propiedad.  
  *(✅ Roles y perfiles oficiales definidos en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Matriz de Roles y Permisos Requeridos (RBAC):**  
  * Para Términos contractuales, disolución e instalación en vía pública: Perfil / Rol `Contratos`. *(✅ Confirmado).*  
  * Para Titulares y Modalidades con/sin renta de infraestructura, piso, subarrendamientos, espacios adicionales y servidumbres de paso: Perfil / Rol `Operaciones`. *(✅ Confirmado).*  
  *(✅ [Dato Confirmado]: Mismo tratamiento que en `HU-SIT-007`: No existe perfil 'Superadministrador' ni 'Soporte Técnico'. Todo acceso se rige estrictamente por la matriz oficial de roles y permisos definida en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md). Los administradores cuentan con control total en el inventario si poseen el rol asignado en el sistema; no existe bypass no documentado).*
- **Acción / Necesidad (Quiero):** Importar en lote archivos estructurados (Excel `.xlsx` o CSV `.csv`) para actualizar las condiciones de arrendamiento, cánones de renta, plazos contractuales, razones sociales de propietarios y régimen de tenencia física de múltiples sitios en una sola operación, validando la coherencia de montos, divisas, fechas y catálogos corporativos.  
  *(✅ Enunciado operativo homologado).*
- **Valor / Beneficio (Para):** Mantener al día la información económica, legal e inmobiliaria de los sitios celulares, asegurar la correcta imputación de costos de renta, evitar contingencias contractuales por vencimiento de plazos forzosos o preavisos y garantizar la trazabilidad inmutable de los convenios de infraestructura en todo el inventario activo.  
  *(✅ Beneficio de calidad de datos, gobierno legal-económico y eficiencia operativa confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El despliegue y permanencia de infraestructura de telecomunicaciones requiere la suscripción y administración continua de acuerdos inmobiliarios con propietarios privados, operadores coubicados, torreros corporativos y entidades gubernamentales. El parque de sitios celulares mantiene regímenes diferenciados según el elemento físico sobre el cual se pacta la tenencia (la torre o infraestructura, el suelo o piso, subarrendamientos, áreas adicionales de equipamiento y derechos de paso) y según su condición económica (modalidades onerosas con renta y modalidades gratuitas o cedidas sin renta).  
  Actualizar estos acuerdos contrato por contrato a través de la ficha técnica individual genera sobrecostos operativos, retrasos en la regularización masiva de adendas tarifarias y riesgos de contingencias legales por vencimiento inadvertido de plazos forzosos o preavisos de rescisión. El motor de importación masiva resuelve esta problemática implementando las reglas de validación y actualización en lote para las 10 opciones contractuales e inmobiliarias del selector "¿Qué vas a actualizar?":
  1. "Propietario de infraestructura con renta"
  2. "Propietario de infraestructura sin renta"
  3. "Propietario de piso con renta"
  4. "Propietario de piso sin renta"
  5. "Propietario de piso subarrendamiento con renta"
  6. "Propietario de piso subarrendamiento sin renta"
  7. "Propietario de espacio adicional con renta"
  8. "Propietario de espacio adicional sin renta"
  9. "Propietario de servidumbre de paso" (Acceso al sitio)
  10. "Términos contractuales, disolución e instalación en vía pública" (Condiciones globales de arrendamiento)

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario autenticado accede a la plataforma Sites Inventory y valida que su sesión posea el Rol `Contratos` o el Rol `Operaciones` según la modalidad requerida.
  2. En el menú de navegación lateral, despliega la sección principal **"CÓDIGO UNICOS"** y hace clic en **"IMPORTADOR MASIVO"**.
  3. En la pestaña del **Paso 1 ("Importar archivo")**, despliega el selector **"¿Qué vas a actualizar?"** y escoge una de las 10 modalidades contractuales cubiertas por esta historia.
  4. Presiona **"DESCARGAR PLANTILLA BASE"** para obtener el archivo Excel preformateado con las cabeceras requeridas. Opcionalmente, presiona **"DESCARGAR CATALOGOS"** para revisar la lista homologada de razones sociales, tipos de adquisición, monedas y clasificaciones de terceros.
  5. Completa localmente la plantilla, selecciona el archivo resultante (`.xlsx` o `.csv`, con tamaño menor o igual a 1,000 KB / 1 MB o hasta 15,000 filas conforme al motor base `HU-SIT-005`) y presiona el botón primario **"CONTINUAR"**.

- **Flujo Secuencial de las Casuísticas en el Wizard (✅ Entregado):**  
  - **Paso 1 ("Importar archivo"):**  
    * El sistema evalúa reactivamente el token del usuario (`Contratos` para la opción 10; `Operaciones` para las opciones 1 a 9; o `Administrador` con control total). Si el usuario carece del rol correspondiente, dicha opción **no aparece en el menú desplegable** "¿Qué vas a actualizar?" (denegación silenciosa por filtrado en frontend).
    * Valida que el archivo no esté vacío y cumpla con la extensión admitida (`.xlsx` o `.csv`).
    * Al presionar "CONTINUAR", se procesa la estructura tabular preliminar y se emite la notificación toast `MSG-SIT-INF-005` (*"Archivo procesado."*), trasladando la vista al Paso 2.
  - **Paso 2 ("Verificar y validar"):**  
    * El sistema presenta el mapeo interactivo de columnas con botón de deselección rápida (`x`). El campo `Código Único` permanece fijo y obligatorio.
    * Al presionar **"VERIFICAR Y VALIDAR"**, el backend ejecuta las validaciones sintácticas y de negocio:
      - Valida existencia del código único en inventario activo (`RN-SIT-032`).
      - Para esquemas con renta: Valida canon mayor a cero (`RN-SIT-050`, `MSG-SIT-ERR-042`) y divisa oficial PEN o USD (`RN-SIT-050`, `MSG-SIT-ERR-043`).
      - Para esquemas con vigencia: Valida formato de fecha desde 1990 (`RN-SIT-049`, `MSG-SIT-ERR-045`) y fecha de fin estrictamente posterior a fecha de inicio (`RN-SIT-049`, `MSG-SIT-ERR-044`).
      - Para parámetros de plazo: Valida números enteros no negativos para plazo en años y preaviso en días (`RN-SIT-051`).
      - Para titulares: Valida concordancia estricta de razón social contra empresas homologadas (`RN-SIT-052`, `MSG-SIT-ERR-046`) y clasificación de terceros autorizada (`RN-SIT-052`, `MSG-SIT-ERR-048`).
      - Para términos de disolución: Valida pertenencia al catálogo de plazos forzosos/penalidades (`RN-SIT-053`, `MSG-SIT-ERR-047`) y congruencia con el tipo de adquisición (`RN-SIT-053`).
      - Para vía pública: Si se marca 'Sí', valida concordancia con el régimen de dominio público sin canon privado a terceros (`RN-SIT-054`).
    * Se despliega la grilla de validación con badges de estado `OK` o `ERROR`. En caso de fallo, la columna `Observación` expone el mensaje literal del catálogo oficial (ej: mensajes `MSG-SIT-ERR-041` a `MSG-SIT-ERR-049`).
    * El usuario puede descargar las observaciones detectadas mediante el botón **"EXPORTAR"**.
  - **Paso 3 ("Confirmar e iniciar importación"):**  
    * Al presionar **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**, se interrumpe la acción mediante el diálogo modal `MSG-SIT-CNF-002` informando el número total de registros válidos.
    * Tras la confirmación del gestor, el motor procesa y persiste de forma aislada y transaccional únicamente los registros con estado `OK` (`RN-SIT-035`). Las filas con `ERROR` se omiten automáticamente sin abortar la operación del resto del lote.
    * Cada registro exitoso inserta de forma atómica su traza en la bitácora histórica de auditoría bajo la etiqueta `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`, `RN-SIT-031`).
    * Los registros conformes conmutan su badge a verde `ACTUALIZADO CORRECTAMENTE`, se notifica el toast `MSG-SIT-SUC-003` y se habilita el botón **"EXPORTAR"** del informe final.

- **Paso posterior en la operación y trazabilidad (✅ Entregado):**  
  1. **Grilla Principal de Códigos Únicos (`HU-SIT-001`):**  
     - El gestor localiza los sitios actualizados mediante búsqueda por código o razón social y accede a su menú de acciones ("Ver Detalle", "Editar Código", "Ver Log").
  2. **Ficha Técnica del Sitio (`HU-SIT-002`):**  
     - En la **Pestaña "Infraestructura y Contratos" / "Propietarios y Renta"**:
       * Fieldset "Infraestructura": Refleja el nuevo titular, razón social, tipo de adquisición y canon periódico si aplica.
       * Fieldset "Piso / Terreno": Refleja el propietario de piso, modalidad de renta pactada y vigencia.
       * Fieldset "Subarrendamientos": Refleja las condiciones del subarrendamiento con o sin renta.
       * Fieldset "Espacios Adicionales": Refleja la regularización de áreas complementarias autorizadas.
       * Fieldset "Servidumbre de Paso": Muestra las condiciones del acceso vial/peatonal y su costo si es oneroso.
       * Fieldset "Términos Contractuales": Refleja la fecha de fin de contrato, disolución contractual, días de preaviso, clasificación jurídica y el indicativo de instalación en vía pública.
  3. **Visor de Log de Auditoría ("Ver Log de Código"):**  
     - Audita las entradas generadas con fecha, hora, usuario en sesión, canal `"IMPORTACIÓN MASIVA"` y tabla comparativa de valores anteriores vs. valores nuevos para cada campo económico, legal o contractual modificado.

- **Premisas de Estado Operativo (✅ Entregado):**  
  - Todo Código Único debe existir previamente en el inventario activo de Sites Inventory (`RN-SIT-032`, `MSG-SIT-ERR-041`).
  - Los códigos pertenecientes a Búsqueda y Saneamiento (`BYS`) aún no formalizados en Códigos Únicos se rechazan de manera estricta (`MSG-SIT-ERR-014`).
  - La importación masiva opera exclusivamente como mecanismo de actualización de atributos contractuales existentes; no permite el alta de nuevos sitios ni la rescisión material de contratos sin respaldo.
  - Las modalidades "Sin Renta" inhabilitan cualquier asignación de canon o divisa, garantizando la consistencia económica del inventario.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Selector de Casuística en Paso 1 del Wizard y Matriz de Permisos (RBAC)

| Control en Pantalla | Tipo de Control | Valor / Opción Interna | Perfil / Rol RBAC Requerido | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| **Opción 1** | Elemento de lista desplegable | Propietario de infraestructura con renta | Rol: `Operaciones` | ✅ Habilita descarga de plantilla base y catálogos de razones sociales y monedas. |
| **Opción 2** | Elemento de lista desplegable | Propietario de infraestructura sin renta | Rol: `Operaciones` | ✅ Habilita descarga de plantilla simplificada sin campos económicos. |
| **Opción 3** | Elemento de lista desplegable | Propietario de piso con renta | Rol: `Operaciones` | ✅ Habilita descarga de plantilla con canon y vigencias sobre el predio raíz. |
| **Opción 4** | Elemento de lista desplegable | Propietario de piso sin renta | Rol: `Operaciones` | ✅ Habilita plantilla sin exigencia de canon para piso cedido o municipal. |
| **Opción 5** | Elemento de lista desplegable | Propietario de piso subarrendamiento con renta | Rol: `Operaciones` | ✅ Habilita plantilla de subarrendamiento oneroso sobre el predio. |
| **Opción 6** | Elemento de lista desplegable | Propietario de piso subarrendamiento sin renta | Rol: `Operaciones` | ✅ Habilita plantilla de subarrendamiento gratuito o en comodato. |
| **Opción 7** | Elemento de lista desplegable | Propietario de espacio adicional con renta | Rol: `Operaciones` | ✅ Habilita plantilla para áreas complementarias de gabinetes o antenas con costo. |
| **Opción 8** | Elemento de lista desplegable | Propietario de espacio adicional sin renta | Rol: `Operaciones` | ✅ Habilita plantilla para áreas adicionales cedidas sin cargo periódico. |
| **Opción 9** | Elemento de lista desplegable | Propietario de servidumbre de paso | Rol: `Operaciones` | ✅ Habilita plantilla para modelar el acceso físico vial/peatonal (con/sin renta). |
| **Opción 10** | Elemento de lista desplegable | Términos contractuales, disolución e instalación en vía pública | Perfil: `Contratos` | ✅ Habilita plantilla de términos globales, disolución, preaviso y vía pública. |

*(✅ [Dato Confirmado]: Al igual que en `HU-SIT-006`, se permite la asignación y combinación múltiple de roles para un mismo usuario mediante un selector de chips/etiquetas en el módulo de seguridad. Los privilegios y capacidades de acceso son acumulativos a través de la agregación de roles y scopes en el token JWT/claims de sesión, permitiendo que un usuario opere simultáneamente las casuísticas de `Operaciones` y `Contratos` si cuenta con ambos roles asignados).*

---

### 3.2 Matriz de Columnas por Casuística en Archivos de Entrada (Plantillas)

#### A. Esquema Común: Modalidades "Con Renta"
*Aplica a:* Propietario de infraestructura con renta, Propietario de piso con renta, Propietario de piso subarrendamiento con renta, y Propietario de espacio adicional con renta.

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico (ej: `LI00001`) | **Sí** | Identificador unívoco del sitio. Sanitizado con regex unicode. Valida existencia en inventario activo y exclusión de BYS. | `RN-SIT-032` | `MSG-SIT-ERR-041` / `MSG-SIT-ERR-014` |
| `Tipo de Adquisición` | Texto (catálogo) | **Sí** | Catálogo oficial: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social / Arrendador` | Texto (catálogo corporativo) | **Sí** | Catálogo de empresas del sector (ATC, Telxius, SBA Torres, Torres Unidas, etc.) u operador formal. | `RN-SIT-052` | `MSG-SIT-ERR-046` |
| `Clasificación del Tercero` | Texto (catálogo) | **Sí** | Catálogo oficial: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. | `RN-SIT-052` | `MSG-SIT-ERR-048` |
| `Nombres y Apellidos del Titular` | Texto libre (máx. 150 caracteres) | No | Identificación de la persona natural propietaria o representante legal del arrendador corporativo. | `RN-SIT-034` | N/A |
| `Monto de Renta` | Numérico decimal (ej: `1500.50`) | **Sí** | Canon periódico acordado. Debe ser un valor estrictamente mayor a cero ($\text{Monto} > 0$). Se prohíbe cero o negativo. | `RN-SIT-050` | `MSG-SIT-ERR-042` |
| `Tipo de Moneda` | Texto (catálogo) | **Sí** | Moneda autorizada del contrato: `PEN` (Soles) o `USD` (Dólares Americanos). | `RN-SIT-050` | `MSG-SIT-ERR-043` |
| `Fecha de Inicio de Contrato` | Fecha (`DD/MM/YYYY`) | **Sí** | Fecha formal de inicio de vigencia contractual. Debe ser mayor o igual al `01/01/1990`. | `RN-SIT-049` | `MSG-SIT-ERR-045` |
| `Fecha de Fin de Contrato` | Fecha (`DD/MM/YYYY`) | **Sí** | Fecha de culminación pactada. Debe ser estrictamente posterior a la fecha de inicio ($\text{Fin} > \text{Inicio}$) y $\ge 1990$. | `RN-SIT-049` | `MSG-SIT-ERR-044` / `MSG-SIT-ERR-045` |
| `Tipo de Plazo / Disolución Contractual` | Texto (catálogo) | **Sí** | Catálogo oficial: `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso con penalidad`, `Plazo no forzoso con penalidad`. | `RN-SIT-053` | `MSG-SIT-ERR-047` |
| `Plazo de Contrato (Años)` | Numérico entero ($\ge 0$) | No | Años de duración formal del contrato. No admite valores decimales ni negativos. | `RN-SIT-051` | `MSG-SIT-ERR-015` |
| `Límite de Días / Preaviso` | Numérico entero ($\ge 0$) | No | Días mínimos requeridos para notificar formalmente la rescisión o renovación antes del vencimiento. | `RN-SIT-051` | `MSG-SIT-ERR-015` |

---

#### B. Esquema Común: Modalidades "Sin Renta"
*Aplica a:* Propietario de infraestructura sin renta, Propietario de piso sin renta, Propietario de piso subarrendamiento sin renta, y Propietario de espacio adicional sin renta.

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Identificador del sitio en inventario activo. Sanitizado con regex unicode. | `RN-SIT-032` | `MSG-SIT-ERR-041` / `MSG-SIT-ERR-014` |
| `Tipo de Adquisición` | Texto (catálogo) | **Sí** | Catálogo oficial (`Propio`, `Tercero`, `Comunidad`, etc.). | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social / Titular` | Texto | **Sí** | Razón social o entidad cedente que facilita el espacio o infraestructura sin cobro. | `RN-SIT-034` | `MSG-SIT-ERR-016` |
| `Tipo de Plazo` | Texto (catálogo) | No | Régimen de permanencia o convenio interinstitucional. | `RN-SIT-053` | `MSG-SIT-ERR-047` |

> ℹ️ **Nota de Negocio:** En todas estas opciones el sistema fija automáticamente la condición económica como `"Sin Renta"` (`RN-SIT-050`), deshabilitando de forma permanente la exigencia de montos y divisas.

---

#### C. Casuística: "Propietario de Servidumbre de Paso" (Acceso al sitio)

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Código único del sitio objetivo con derecho de acceso. | `RN-SIT-032` | `MSG-SIT-ERR-041` |
| `Tipo de Adquisición` | Texto (catálogo) | **Sí** | Catálogo oficial de adquisición para servidumbres. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social / Titular de Paso` | Texto | **Sí** | Titular del predio sirviente que otorga el derecho de paso hacia la estación. | `RN-SIT-034` | `MSG-SIT-ERR-016` |
| `Nombres y Apellidos del Otorgante` | Texto libre | No | Nombre del propietario o apoderado que suscribe la servidumbre. | `RN-SIT-034` | N/A |
| `Condición de Renta` | Texto categórico (`Con Renta` / `Sin Renta`) | **Sí** | Define si el acceso conlleva retribución económica periódica o es gratuito. | `RN-SIT-050` | `MSG-SIT-ERR-015` |
| `Monto de Renta` | Numérico decimal | **Condicional** | Obligatorio y mayor a cero ($\text{Monto} > 0$) si `Condición de Renta = 'Con Renta'`. Deshabilitado si es 'Sin Renta'. | `RN-SIT-050` | `MSG-SIT-ERR-042` |
| `Tipo de Moneda` | Texto (`PEN` / `USD`) | **Condicional** | Obligatorio si `Condición de Renta = 'Con Renta'`. | `RN-SIT-050` | `MSG-SIT-ERR-043` |

---

#### D. Casuística: "Términos Contractuales, Disolución e Instalación en Vía Pública"

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Identificador oficial del sitio en inventario activo. | `RN-SIT-032` | `MSG-SIT-ERR-041` |
| `Fecha de Fin de Contrato` | Fecha (`DD/MM/YYYY`) | **Sí** | Fecha de vencimiento contractual general. Validada $\ge 01/01/1990$. | `RN-SIT-049` | `MSG-SIT-ERR-045` |
| `Disolución Contractual` | Texto (catálogo) | **Sí** | Catálogo oficial: `Plazo forzoso`, `Plazo no forzoso`, con o sin penalidad. | `RN-SIT-053` | `MSG-SIT-ERR-047` |
| `Indicativo de Renta Global` | Texto (`Con renta` / `Sin renta`) | **Sí** | Declara la condición económica general del sitio. | `RN-SIT-050` | `MSG-SIT-ERR-015` |
| `Tipo de Adquisición` | Texto (catálogo) | **Sí** | Modalidad formal de incorporación de la infraestructura. | `RN-SIT-033` | `MSG-SIT-ERR-015` |
| `Razón Social` | Texto (catálogo corporativo) | **Sí** | Razón social del arrendador corporativo o empresa torrera titular. | `RN-SIT-052` | `MSG-SIT-ERR-046` |
| `Clasificación del Tercero` | Texto (catálogo) | **Sí** | Naturaleza jurídica del titular según catálogo oficial. | `RN-SIT-052` | `MSG-SIT-ERR-048` |
| `Nombres y Apellidos del Arrendador` | Texto libre | No | Identificación de la contraparte física o representante autorizado. | `RN-SIT-034` | N/A |
| `Instalación en Vía Pública` | Texto (`Sí` / `No`) | **Sí** | Si es `'Sí'`, el sitio se regulariza bajo dominio público municipal (`RN-SIT-054`). | `RN-SIT-054` | `MSG-SIT-ERR-015` |

---

### 3.3 Controles de Validación en Paso 2 y Ejecución en Paso 3

| Control en Pantalla | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Notificación Toast Paso 2** | Mensaje flotante | Despliega *"Archivo procesado."* (`MSG-SIT-INF-005`). | ✅ Confirmado. |
| **Mapeo Dinámico de Columnas** | Selectores con botón de deselección rápida (`x`) | Mapea las cabeceras del archivo según la casuística seleccionada. El campo `Código Único` permanece fijo y mandatorio. | ✅ Confirmado. |
| **Botón VERIFICAR Y VALIDAR** | Botón de acción primario | Ejecuta las validaciones de negocio, montos, vigencias y catálogos (`RN-SIT-049` a `RN-SIT-054`). | ✅ Confirmado. |
| **Badge Cantidad de Errores** | Badge semántico | Muestra *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`). | ✅ Confirmado. |
| **Grilla de Validación** | Tabla de resultados | Columnas: `Código Único`, `Estado` (Badge `OK` / `ERROR`), `Observación` (Detalle explicativo del error oficial). | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 2)** | Botón secundario | Descarga informe Excel con las inconsistencias detectadas para su subsanación. | ✅ Confirmado. |
| **Botón CONFIRMAR Y COMENZAR IMPORTACIÓN** | Botón primario (Paso 3) | Despliega diálogo modal `MSG-SIT-CNF-002` y ejecuta persistencia exclusiva de registros `OK`. | ✅ Confirmado. |
| **Grilla de Estado Final** | Tabla con badges actualizados | Filas procesadas actualizan su badge a verde `ACTUALIZADO CORRECTAMENTE`. Filas inconsistentes permanecen en `ERROR`. | ✅ Confirmado. |
| **Toast de Culminación** | Mensaje flotante | Emite `MSG-SIT-SUC-003` informando el total de registros actualizados. | ✅ Confirmado. |
| **Botón EXPORTAR (Paso 3)** | Botón secundario | Descarga el reporte final consolidado de importación y auditoría. | ✅ Confirmado. |

---

### 3.4 Impacto y Controles en la Grilla Principal de Códigos Únicos (HU-SIT-001)

| Columna / Elemento en Grilla | Tipo de Control Visual | Comportamiento Posterior a la Importación Masiva |
| :--- | :--- | :--- |
| **Columna 'Código Único'** | Enlace / Texto | Permite ubicar los sitios procesados mediante búsqueda textual o filtros combinados y navegar a su ficha técnica. |
| **Columna 'Propietario / Arrendador'** | Texto | Muestra la nueva razón social homologada del arrendador principal tras la importación. |
| **Columna 'Tipo Adquisición'** | Badge / Texto | Refleja la modalidad de adquisición actualizada (`Torrero`, `Propio`, `OIMR`, `Tercero`, etc.). |
| **Menú de Acciones por Fila** | Menú contextual | Permite acceder a "Ver Detalle", "Editar Código" y "Ver Log de Código" para constatar los términos actualizados. |

---

### 3.5 Impacto y Controles en la Ficha Técnica de Detalle (HU-SIT-002)

#### A. Pestaña "Infraestructura y Contratos" / "Propietarios y Renta" > Fieldset "Infraestructura"
*Aplica tras casuísticas de Propietario de Infraestructura (con o sin renta).*

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Tipo de Adquisición** | Selector desplegable | Refleja la modalidad actualizada (`Propio`, `Torrero`, `OIMR`, etc.). |
| **Razón Social / Arrendador** | Selector del catálogo oficial | Muestra la empresa torrera o propietaria asignada del maestro corporativo. |
| **Clasificación del Tercero** | Selector desplegable | Refleja la figura jurídica (`Persona Jurídica`, `Organismo Gubernamental`, etc.). |
| **Titular / Representante** | Input de texto | Muestra los nombres y apellidos del titular o representante actualizados. |
| **Condición de Renta** | Badge / Texto | Indica `Con Renta` o `Sin Renta`. |
| **Monto de Renta** | Input numérico decimal | Muestra el canon periódico persistido (solo si es Con Renta). |
| **Moneda** | Badge / Selector | Muestra `PEN` o `USD` (solo si es Con Renta). |
| **Vigencia (Inicio - Fin)** | Campos de fecha | Refleja las fechas de inicio y fin contractuales validadas cronológicamente. |
| **Disolución / Tipo de Plazo**| Selector desplegable | Refleja la modalidad de plazo forzoso o no forzoso y penalidades pactadas. |
| **Plazo (Años) y Preaviso** | Inputs numéricos | Muestra los años de vigencia pactados y el límite de días de notificación previa. |

---

#### B. Pestaña "Infraestructura y Contratos" > Fieldset "Piso / Suelo y Subarrendamientos"
*Aplica tras casuísticas de Propietario de Piso y Subarrendamiento (con o sin renta).*

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Propietario del Piso** | Texto / Selector | Refleja la razón social o titular del suelo sobre el cual se emplaza la estación. |
| **Condición de Renta del Piso**| Badge | Muestra la condición económica asignada (`Con Renta` o `Sin Renta`). |
| **Canon de Piso y Moneda** | Campos numéricos y divisa | Muestra el monto y moneda pactados para el arrendamiento del predio base. |
| **Subarrendador de Piso** | Texto / Selector | Muestra la contraparte del subarrendamiento y sus términos económicos si aplican. |

---

#### C. Pestaña "Infraestructura y Contratos" > Fieldset "Espacios Adicionales y Servidumbre de Paso"
*Aplica tras casuísticas de Espacio Adicional y Servidumbre de Paso.*

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Espacio Adicional Autorizado**| Checkbox / Badge | Indica la afectación de área adicional con o sin canon periódico complementario. |
| **Titular de Servidumbre de Paso**| Input de texto | Refleja la razón social u otorgante del predio sirviente que concede el acceso vial/peatonal. |
| **Costo de Servidumbre** | Input numérico / Moneda | Muestra el costo del derecho de paso si fue declarado bajo modalidad Con Renta. |

---

#### D. Pestaña "Infraestructura y Contratos" > Fieldset "Términos Contractuales y Vía Pública"
*Aplica tras casuística de Términos Contractuales, Disolución e Instalación en Vía Pública.*

| Campo en Ficha | Tipo de Control | Comportamiento tras la Importación Masiva |
| :--- | :--- | :--- |
| **Fecha de Fin de Contrato** | Campo de fecha | Refleja el vencimiento formal consolidado del acuerdo de sitio. |
| **Régimen de Disolución** | Selector / Badge | Muestra el tipo de plazo forzoso y condiciones de penalidad por rescisión anticipada. |
| **Instalación en Vía Pública** | Badge / Toggle | Muestra `Sí` o `No`. Si es `Sí`, bloquea cánones de renta privada sobre el suelo (`RN-SIT-054`). |

---

#### E. Pantalla de Auditoría: "Ver Log de Código" (`/uniquecodes/logdetails/{codigo}`)

| Elemento de Auditoría | Tipo de Dato | Contenido Registrado por la Importación Masiva (`RN-SIT-036`, `RN-SIT-031`) |
| :--- | :--- | :--- |
| **Fecha y Hora** | Timestamp | Marca de tiempo exacta (UTC/zona horaria local) de la persistencia transaccional. |
| **Usuario Responsable** | Texto | Identificador y nombre del Gestor de Contratos u Operaciones autenticado en sesión. |
| **Acción / Origen** | Etiqueta de auditoría | Registra explícitamente el origen `"IMPORTACIÓN MASIVA"`. |
| **Atributos Modificados** | Lista comparativa | Muestra lado a lado el `Valor Anterior` y el `Valor Nuevo` para cada campo económico, contractual o de titularidad alterado (Monto, Moneda, Fechas, Razón Social, Plazos, Vía Pública). |

---

### 3.6 Fuera de Alcance para esta Historia de Usuario

> 🚫 **Fuera de Alcance:**
> - Creación de nuevos Códigos Únicos de Sitio desde este importador (debe gestionarse mediante el formulario individual `HU-SIT-003` o el flujo de B&S).
> - Pago transaccional bancario, facturación electrónica o liquidación contable de cánones de renta (estas operaciones son orquestadas en SAP/ERP financiero fuera del inventario técnico).
> - Suscripción o firma digital de adendas contractuales (la gestión documental y de firmas electrónicas reside en el gestor documental legal).
> - Modificación masiva de atributos geográficos o de ingeniería de torre (cubiertos en `HU-SIT-005` y `HU-SIT-007`).
> - Eliminación física o depuración irreversible de registros contractuales históricos en base de datos.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-049`**| **Integridad Cronológica de Fechas Contractuales y Vigencia** | Fecha Fin debe ser estrictamente posterior a Fecha Inicio ($\text{Fin} > \text{Inicio}$, `MSG-SIT-ERR-044`). Ambas deben ser fechas calendario válidas desde el `01/01/1990` en adelante (`MSG-SIT-ERR-045`). | ✅ Validado formalmente. |
| **`RN-SIT-050`**| **Coherencia Económica en Modalidades de Arrendamiento con Renta** | En esquemas "Con Renta", Monto debe ser numérico mayor a cero ($\text{Monto} > 0$, `MSG-SIT-ERR-042`) y Tipo de Moneda debe ser `PEN` o `USD` obligatorio (`MSG-SIT-ERR-043`). En "Sin Renta", se deshabilita la exigencia económica fijando el valor no oneroso. | ✅ Validado formalmente. |
| **`RN-SIT-051`**| **Consistencia Numérica en Plazos Contractuales y Días de Preaviso** | Plazo de Contrato en Años y Límite de Días / Preaviso deben ser números enteros mayores o iguales a cero ($\ge 0$). | ✅ Validado formalmente. |
| **`RN-SIT-052`**| **Validación contra Catálogos Homologados de Arrendadores y Clasificación de Terceros** | Razón Social debe coincidir exactamente con el catálogo corporativo de empresas homologadas (`MSG-SIT-ERR-046`). Clasificación de Tercero debe pertenecer al catálogo oficial (`MSG-SIT-ERR-048`). | ✅ Validado formalmente. |
| **`RN-SIT-053`**| **Coherencia entre Tipo de Adquisición y Condiciones de Disolución Contractual** | El tipo de plazo debe existir en catálogo (`MSG-SIT-ERR-047`). Si `Tipo de Adquisición = Propio`, no se admiten términos de penalidad por rescisión a terceros. | ✅ Validado formalmente. |
| **`RN-SIT-054`**| **Restricción Inmobiliaria por Instalación en Vía Pública y Dominio Público** | Si `Instalación en Vía Pública = 'Sí'`, el régimen de tenencia física de piso y titularidad se sujeta a condiciones de dominio público sin canon privado a terceros. | ✅ Validado formalmente. |
| **`RN-SIT-055`**| **Segregación de Perfiles y Roles RBAC para Gestión Contractual e Inmobiliaria** | Perfil `Contratos` restringido a Términos Contractuales y Vía Pública. Perfil `Operaciones` autorizado para titulares y componentes físicos con/sin renta. Intento no autorizado bloquea proceso con `MSG-SIT-ERR-049`. | ✅ [Dato Confirmado]: Similar a `HU-SIT-007`, la opción no aparece en el menú desplegable (denegación silenciosa en frontend si el usuario no tiene el rol o permiso correspondiente). A nivel de backend se responde con `HTTP 403 Forbidden` (`MSG-SIT-ERR-049`). No existen perfiles `Superadministrador` ni `Soporte Técnico`; la seguridad se rige estrictamente por [`permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md). |
| **`RN-SIT-005`** | **Control de Acceso y Segregación RBAC** | Valida la posesión de roles autorizados antes de procesar el archivo cargado. | ✅ Validado formalmente. |
| **`RN-SIT-031`** | **Auditoría Transaccional Obligatoria de Edición** | Toda persistencia sobre la ficha del sitio debe estar atada de forma atómica a la bitácora histórica. Falla aborta la operación (`MSG-SIT-ERR-013`). | ✅ Validado formalmente. |
| **`RN-SIT-032`** | **Validación de Existencia de Código Único y Ámbito** | Todo código debe existir en inventario activo y no pertenecer a BYS (`MSG-SIT-ERR-041`, `MSG-SIT-ERR-014`). | ✅ Validado formalmente. |
| **`RN-SIT-033`** | **Validación Estricta contra Catálogos Maestros Oficiales** | Denominaciones de adquisición, monedas y clasificaciones deben coincidir con catálogos oficiales descargables (`MSG-SIT-ERR-015`). | ✅ Validado formalmente. |
| **`RN-SIT-034`** | **Obligatoriedad de Identificadores y Atributos Mandatorios** | El Código Único y campos obligatorios según la casuística no pueden estar vacíos (`MSG-SIT-ERR-016`). | ✅ Validado formalmente. |
| **`RN-SIT-035`** | **Procesamiento Parcial Seguro y Tolerancia a Fallos en Lote** | En el Paso 3 solo se persisten las filas con estado previo `OK`. Registros con `ERROR` se omiten automáticamente sin abortar el lote. | ✅ Validado formalmente. |
| **`RN-SIT-036`** | **Auditoría Integral y Trazabilidad Histórica de Importación Masiva** | Todo cambio masivo persiste log histórico atómico etiquetado como `"IMPORTACIÓN MASIVA"`. Falla de log genera rollback (`MSG-SIT-ERR-013`). | ✅ Validado formalmente. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  * `MSG-SIT-SUC-003`: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
- **Mensaje de Confirmación (Modal Paso 3):**  
  * `MSG-SIT-CNF-002`: *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*
- **Mensajes de Error Específicos Contractuales e Inmobiliarios (Backend Oficial):**  
  * `MSG-SIT-ERR-041`: *"El código único no existe en el inventario activo de sitios."*  
  * `MSG-SIT-ERR-042`: *"Monto de renta inválido: Para contratos con renta, el monto debe ser un valor numérico mayor a cero."*  
  * `MSG-SIT-ERR-043`: *"Moneda requerida: Debe seleccionar un tipo de moneda válido (PEN o USD) para contratos con renta."*  
  * `MSG-SIT-ERR-044`: *"Inconsistencia de fechas: La fecha de fin de contrato debe ser posterior a la fecha de inicio de contrato."*  
  * `MSG-SIT-ERR-045`: *"Fecha inválida: El formato de fecha debe ser DD/MM/YYYY y no puede ser anterior al año 1990."*  
  * `MSG-SIT-ERR-046`: *"Razón social no encontrada: El arrendador ingresado no coincide con el catálogo oficial de empresas homologadas."*  
  * `MSG-SIT-ERR-047`: *"Disolución contractual inválida: El tipo de plazo seleccionado no pertenece al catálogo autorizado."*  
  * `MSG-SIT-ERR-048`: *"Clasificación de tercero no permitida: Debe seleccionar una categoría válida (Persona Natural, Persona Jurídica, Comunidad, etc.)."*  
  * `MSG-SIT-ERR-049`: *"No se pudo procesar la solicitud: El sitio seleccionado no permite actualización masiva en este estado operativo."*  
- **Mensajes Generales de Validación del Motor Masivo:**  
  * `MSG-SIT-ERR-014`: *"No se pudo procesar ya que no existe o pertenece a BYS."*  
  * `MSG-SIT-ERR-013`: *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*  
  * `MSG-SIT-ERR-015`: *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*  
  * `MSG-SIT-ERR-016`: *"{nombre_columna} - Este campo es obligatorio."*  
  * `MSG-SIT-ERR-017`: *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*  
  * `MSG-SIT-ERR-018`: *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*  
- **Mensajes Informativos y Badges:**  
  * `MSG-SIT-INF-005`: *"Archivo procesado."*  
  * `MSG-SIT-INF-006`: *"Tabla de resultados: Cantidad de errores: {total_errores}."*  

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Paso 1 - Selector de Entidades y Carga de Archivo
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla inicial del asistente de importación masiva con el selector "¿Qué vas a actualizar?" desplegado, evidenciando las opciones contractuales y de propietarios (`propietario-infraestructura-renta`, `propietario-infraestructura-sin-renta`, `propietario-piso-renta`, `propietario-piso-sin-renta`, `propietario-piso-subarrendamiento-renta`, `propietario-piso-subarrendamiento-sin-renta`, `propietario-espacio-adicional-renta`, `propietario-espacio-adicional-sin-renta`, `servidumbre-paso`, `terminos-contractuales`), los botones "DESCARGAR CATALOGOS" y "DESCARGAR PLANTILLA BASE", el selector de archivo local y el botón "CONTINUAR".  
* **Comportamiento esperado en el nuevo sistema:** Implementar selector reactivo con segregación RBAC dinámica en Angular 17+, restringiendo el acceso según los perfiles `Contratos` u `Operaciones` del token JWT en sesión.

### Referencia Visual 02: Paso 2 - Mapeo Dinámico de Columnas y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 2 mostrando los selectores de columnas con botón de deselección rápida (`x`), el botón "VERIFICAR Y VALIDAR", el botón "EXPORTAR", el badge rojo "Tabla de resultados: Cantidad de errores: [N]" y la grilla de validación con filas en estado `OK` y `ERROR` exponiendo observaciones de negocio (monto inválido, inconsistencia de fechas o razones sociales no homologadas).  
* **Comportamiento esperado en el nuevo sistema:** Grilla interactiva con soporte para filtrado en memoria por estado (Todos, Solo OK, Solo Errores), visualización de tooltips descriptivos para errores de validación de vigencia o divisas y paginación virtual para archivos voluminosos.

### Referencia Visual 03: Paso 3 - Confirmación, Procesamiento Parcial y Persistencia
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 3 tras presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", evidenciando la persistencia exclusiva de registros conformes con badge verde `ACTUALIZADO CORRECTAMENTE`, la exclusión segura de filas con error y la habilitación del botón "EXPORTAR" para descargar el reporte consolidado de ejecución.  
* **Comportamiento esperado en el nuevo sistema:** Barra de progreso porcentual para lotes masivos de contratos, toast de culminación exitosa y emisión asíncrona de eventos Kafka para notificar al sistema de gestión inmobiliaria y financiera.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/uniquecodes/bulk-import`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md) (`FLUJO-SIT-IMPORTACION-MASIVA`).  
- **Historia Base de Infraestructura:** [`04_borradores/HU-SIT-005/HU-SIT-005-input.md`](../HU-SIT-005/HU-SIT-005-input.md) (Motor de Importación y Actualización Masiva en 3 Pasos).  
- **Historias Complementarias del Motor Masivo:**  
  * [`04_borradores/HU-SIT-006/HU-SIT-006-input.md`](../HU-SIT-006/HU-SIT-006-input.md) (Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios).  
  * [`04_borradores/HU-SIT-007/HU-SIT-007-input.md`](../HU-SIT-007/HU-SIT-007-input.md) (Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario).  
- **Ficha de Detalle de Código Único:** [`04_borradores/HU-SIT-002/HU-SIT-002-input.md`](../HU-SIT-002/HU-SIT-002-input.md) (Edición Integral de Código Único y Pestañas de Infraestructura/Contratos).  
- **Catálogo de Reglas del Dominio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-049` a `RN-SIT-055`, `RN-SIT-032` a `RN-SIT-036`, `RN-SIT-005`, `RN-SIT-031`).  
- **Catálogo Oficial de Mensajes:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (`MSG-SIT-SUC-003`, `MSG-SIT-CNF-002`, `MSG-SIT-ERR-041` a `MSG-SIT-ERR-049`, `MSG-SIT-ERR-013` a `MSG-SIT-ERR-018`, `MSG-SIT-INF-005` a `MSG-SIT-INF-006`).  
- **Bounded Context / Microservicio Target:** `sites_inventory_bulk_operations` (`ms-sites-inventory`).  
- **Jira / Requerimiento Origen:** `JIRA-SITES-1108` *(⚠️ Código provisional asignado, pendiente de confirmación formal por el Product Owner).*  
- **Figma / Wireframes To-Be:** *(⚠️ [FALTA AGREGAR POR EL FUNCIONAL]: Wireframes detallados To-Be en Angular 17+ para gestión contractual en lote pendientes de consolidación por el equipo UX/UI).*
