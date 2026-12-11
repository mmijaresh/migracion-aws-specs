# Dominio de Negocio: Sites Inventory (sites_inventory)

> **Identificador Canónico de Dominio:** `sites_inventory` (Alias compatible: `site`)  
> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-SIT-XXX`  
> **Prefijo Oficial de Historias:** `HU-SIT-XXX`  
> **Microservicio Destino en AWS:** `ms-sites-inventory`  
> **Flujos Oficiales de Referencia:**  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md) (`FLUJO-SIT-BAJA-NR`)  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`)  
> - [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
> **Catálogo de Reglas Formales:** [`01_glosario/reglas_negocio/sites_inventory.md`](../reglas_negocio/sites_inventory.md)

---

## 1. Alcance y Contexto del Dominio

El dominio **Sites Inventory (`sites_inventory`)** administra el inventario físico, legal y lógico de estaciones base de telecomunicaciones, torres, antenas, enlaces de microondas y predios de red. Gobierna tres grandes macroprocesos:
1. **Búsqueda y Saneamiento (B&S):** Adquisición, evaluación técnica, ingeniería, contratos, licencias, energía e implementación de nuevos sitios móviles y fijos a través de 8 fases operativas.
2. **Baja de Sitio con Reubicación (R):** Desmantelamiento coordinado de estaciones que originan automáticamente un nuevo requerimiento de alta (candidato) en B&S para salvaguardar la cobertura.
3. **Baja de Sitio sin Reubicación (NR):** Desmontaje físico, recuperación de equipamiento y cierre contable de sitios no requeridos.

### 1.1 Contexto del Sistema Origen (As-Is Legacy)
* **Sistema de Origen:** Sites Inventory / Hublean (`SITES INVENTORY` / `HUBLEAN`).
* **Área Operativa:** Operaciones (INTEGRATEL).
* **Usuarios Clave:** Gestores de operaciones, Gestor implementacion, Gestor Proyecto, Gestor Energia, Gestor Despliegue, Gestor Reubicador, Gestor Contratos, Gestor Legal, Contratista, Torrero.
* **Comportamiento As-Is:** Aplicación web SPA con formularios modales para gestion de alta y baja de sitios de tipos estacion como: EBC, HBTS, CATV, CAV, ERMO, URA,LOCAL, PASIVO, RFO. Asi como la gestion de celdas asociadas a un código único para la generacion de fichas tecnicas para el MTC.

## Conceptos asociados

- requerimiento;
- código de seguimiento;
- contratista;
- torrero;
- TSS;
- FVT;
- Código Único de Sitio;
- altas;
- bajas;
- NR/R;
- saneamiento;
- inventario;
- mantenimiento.

## Módulos SiteInventory

La partición funcional incluye:

1. Códigos Únicos.
2. Búsqueda y Saneamiento.
3. Cell Inventory / Inventario celdas.
4. Baja de sitios.
5. Mantenimiento.


---

## 2. Glosario Oficial de Términos del Dominio

### 2.1 Identificadores y Códigos Maestros
* **`Código Único (C.U.)`:** Identificador oficial y único de un sitio en el inventario activo.
* **`Cod. Seguimiento`:** Código alfanumérico agrupador asignado a un candidato de sitio para todas las operaciones técnicas del Torrero.
* **`CSA`:** Prefijo del Código de Seguimiento aplicado a proyectos del Plan Móvil (Plan de Obras, Regulatorio).
* **`CSR`:** Prefijo del Código de Seguimiento aplicado exclusivamente al Plan de Reubicaciones originadas desde una Baja R.
* **`Sufijo _REEM`:** Nomenclatura obligatoria asignada al nuevo Código Único de una estación reubicada para preservar la trazabilidad del sitio anterior (ej: `SM00681 — REP_SAN_FERNANDO_REEM`).

### 2.2 Modalidades de Infraestructura y Clasificación
* **`TOR-COLO (Coubicación)`:** Tipo de adquisición donde el operador instala equipos en una torre o infraestructura existente propiedad de un tercero o torrero.
* **`TOR-NUEVO (BTS / Construcción Nueva)`:** Tipo de adquisición que implica la construcción desde cero de una nueva estructura soportante.
* **`Greenfield`:** Clasificación de torre emplazada a nivel de terreno natural.
* **`Rooftop`:** Clasificación de torre emplazada sobre la azotea o losa de una edificación existente.
* **`Torrero`:** Empresa colaboradora o proveedora de infraestructura pasiva responsable de la gestión de búsqueda, proyecto, licencias, obra y energía del candidato.

### 2.3 Documentos Técnicos, Legales y Administrativos
* **`FVT / TSS (Ficha de Validación Técnica / Technical Site Survey)`:** Estudio topográfico y técnico de campo cargado por el Torrero para validar la viabilidad del candidato.
* **`FUIT (Formulario Único de Trámite)`:** Formulario administrativo obligatorio ante entidades municipales para la autorización de instalación de infraestructura de telecomunicaciones.
* **`D.J. (Declaración Jurada)`:** Documento legal obligatorio suscrito ante las autoridades municipales para la gestión administrativa y licenciamiento del sitio. Su registro asegura la reserva y generación del Código Único definitivo en el inventario.
* **`PMA (Plan de Monitoreo Arqueológico)`:** Instrumento arqueológico de control y mitigación durante la ejecución de obras civiles en el predio.
* **`CIRA (Certificado de Inexistencia de Restos Arqueológicos)`:** Certificación oficial emitida por el Ministerio de Cultura que acredita la ausencia de vestigios arqueológicos en el terreno.
* **`PEA (Proyecto de Evaluación Arqueológica)`:** Autorización y expediente de prospección arqueológica previo al inicio de obras de infraestructura.
* **`DGAC (Dirección General de Aeronáutica Civil)`:** Autorización y estudio técnico de superficies limitadoras de obstáculos aeronáuticos emitida para torres de telecomunicaciones.
* **`Ficha Exoneración EIA`:** Documento administrativo que certifica la inaplicabilidad de exigencia de un Estudio de Impacto Ambiental detallado.
* **`IGA Complementaria (Instrumento de Gestión Ambiental Complementaria)`:** Herramienta de adecuación ambiental correctiva para instalaciones de telecomunicaciones.
* **`EVAP (Evaluación Preliminar Ambiental)`:** Instrumento ambiental inicial presentado ante la autoridad competente para la clasificación del proyecto.
* **`SEIA (Sistema Nacional de Evaluación de Impacto Ambiental - Semi Desarrollado / Desarrollado)`:** Expediente ambiental integral que evalúa los impactos ambientales de la instalación.
* **`DIA (Declaración de Impacto Ambiental)`:** Instrumento de gestión ambiental preventivo para proyectos de infraestructura con impactos ambientales leves o moderados.
* **`ITS (Informe Técnico Sustentatorio)`:** Modificación o ampliación técnica de infraestructura aprobada que genera impactos no significativos.
* **`PAMA (Programa de Adecuación y Manejo Ambiental)`:** Plan de medidas de control y monitoreo ambiental para la operación continua de la infraestructura.
* **`Licencia Municipal`:** Resolución o autorización municipal otorgada para la instalación y obras de infraestructura de telecomunicaciones.
* **`Uso de Derecho de Vías (MTC)`:** Autorización otorgada por el Ministerio de Transportes y Comunicaciones para la ocupación y uso de franjas de derecho de vía en carreteras o vías nacionales.
* **`LPE (Licencia de Planta Externa / Entrega de Obra)`:** Documento formal de entrega física de obra civil y electromecánica emitido al culminar la construcción.
* **`Reportes AC / DC`:** Informes técnicos independientes de suministro eléctrico en Corriente Alterna (empresa distribuidora) y Corriente Continua (rectificadores y bancos de baterías).
* **`Acta de Aceptación`:** Documento de conformidad técnica suscrito por el Torrero y Gestores TDP previo a la energización final.
* **`Carta de Inicio`:** Autorización formal de encendido y operación de equipos en la estación.
* **`P.E.S. (Puesta en Servicio)`:** Fecha hito mandatoria registrada por el Gestor TDP que formaliza la entrada en producción del sitio y concluye la fase de Implementación.

---

## 3. Catálogo Oficial de Mensajes

### 3.1 Mensajes de Éxito (`MSG-SIT-SUC`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SIT-SUC-001`** | `El Código Único {nombre_estacion} ha sido registrado exitosamente.` | Confirmación de registro exitoso de nuevo código único desde formulario manual. |
| **`MSG-SIT-SUC-002`** | `Los datos han sido guardados satisfactoriamente.` | Modal informativo de confirmación de guardado exitoso tras la edición de atributos de un sitio (`RN-SIT-030`). |
| **`MSG-SIT-SUC-003`** | `Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros.` | Confirmación tras finalizar la importación en lote de Códigos Únicos en Paso 3 (`RN-SIT-035`). |
| **`MSG-SIT-SUC-004`** | `La configuración del código único {codigo_unico} y su vinculación de similares se guardó exitosamente.` | Confirmación tras guardar la vinculación de códigos similares y la asignación del código principal (`RN-SIT-068`). |
| **`MSG-SIT-SUC-005`** | `El código único {codigo_actual} ha sido actualizado correctamente y se ha registrado la reubicación del sitio {codigo_anterior}.` | Confirmación tras guardar la edición con asociación de reubicación exitosa (`RN-SIT-075`). |
| **`MSG-SIT-SUC-006`** | `La descarga del reporte de celdas se ha generado exitosamente.` | Confirmación de exportación técnica de celdas en formato CSV (`RN-SIT-088`). |
| **`MSG-SIT-SUC-007`** | `La descarga del reporte geográfico se ha generado exitosamente.` | Confirmación de exportación geográfica de celdas en formato CSV (`RN-SIT-088`). |
| **`MSG-SIT-SUC-010`** | `El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente.` | Confirmación de requerimiento registrado con código correlativo generado. |
| **`MSG-SIT-SUC-011`** | `Archivo procesado con éxito.` | Notificación emergente al confirmar y persistir el lote de registros válidos en el Paso 3 del importador. |
| **`MSG-SIT-SUC-012`** | `La celda se ha actualizado correctamente.` | Notificación Toast superior tras guardar exitosamente los cambios de una celda en edición individual (`RN-SIT-167`, homologa `MSG-SUC-CEL-001`). |
| **`MSG-SIT-SUC-013`** | `Iniciando descarga del respaldo correspondiente al periodo {periodo}...` | Notificación Toast inmediata al solicitar la descarga de un respaldo histórico en Repositorio Reportes (`RN-SIT-181`, homologa `MSG-SUC-020`). |
| **`MSG-SIT-SUC-014`** | `Modelo de antena guardado con éxito.` | Notificación Toast superior tras guardar exitosamente el modelo de antena y sus frecuencias asociadas (`RN-SIT-196`, homologa `MSG-SUC-001`). |
| **`MSG-SIT-SUC-015`** | `El modelo de antena ha sido actualizado correctamente.` | Notificación Toast superior tras actualizar satisfactoriamente el modelo de antena y sus frecuencias asociadas (`RN-SIT-205`, homologa `MSG-SUC-002`). |
| **`MSG-SIT-SUC-016`** | `Controlador(es) guardado exitosamente` | Notificación Toast superior tras registrar satisfactoriamente uno o varios controladores en el catálogo maestro (`RN-SIT-217`, homologa `MSG-SUC-001`). |
| **`MSG-SIT-SUC-017`** | `Controlador guardado exitosamente` | Notificación Toast superior tras actualizar satisfactoriamente el nombre de un controlador en el catálogo maestro (`RN-SIT-221`, homologa `MSG-SUC-001`). |

### 3.2 Mensajes de Error y Validación (`MSG-SIT-ERR`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :---: |
| **`MSG-SIT-ERR-001`** | `El departamento {nombre_departamento} no existe en el maestro de departamentos.` | Validacion backend |
| **`MSG-SIT-ERR-002`** | `No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.` | Error general de recuperacion de datos |
| **`MSG-SIT-ERR-003`** | `El sustento de reubicación es obligatorio y debe cumplir con las extensiones permitidas (máx. 10MB).` | Archivo obligatorio y peso maximo |
| **`MSG-SIT-ERR-004`** | `El sitio con Código Único {codigo_unico} no existe o no se encuentra disponible en el inventario.` | Validación al consultar por URL o buscar un sitio inexistente en la ficha de detalle. |
| **`MSG-SIT-ERR-005`** | `Existen campos obligatorios pendientes de completar. Por favor revise las pestañas del formulario.` | Error de validación al presionar GUARDAR con campos obligatorios vacíos en cualquiera de las 3 pestañas. |
| **`MSG-SIT-ERR-006`** | `El formato de coordenadas es inválido. Use formato decimal con punto (.) ej. -12.345678.` | Error de formato al ingresar coordenadas con comas u otros caracteres inválidos. |
| **`MSG-SIT-ERR-007`** | `El nombre de estación o código único ya se encuentra registrado en el inventario.` | Validación de unicidad backend al intentar guardar una estación con nombre o código existente. |
| **`MSG-SIT-ERR-008`** | `La Fecha Inicial de Puesta en Servicio (P.E.S.) es obligatoria cuando el estado de requerimiento de alta es 'Finalizado implementación'.` | Validación de obligatoriedad condicional de fecha P.E.S. al guardar formulario (regla RN-SIT-020). |
| **`MSG-SIT-ERR-009`** | `No cuenta con los permisos requeridos para modificar este campo o sección del sitio.` | Control de acceso RBAC granular en edición de sitio (`RN-SIT-027`). |
| **`MSG-SIT-ERR-013`** | `No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario.` | Falla transaccional en el guardado de la bitácora de auditoría (`RN-SIT-031`). |
| **`MSG-SIT-ERR-014`** | `No se pudo procesar ya que no existe o pertenece a BYS.` | Validación en Paso 2 cuando el Código Único no existe en Sites Inventory o pertenece al módulo no gestionado de B&S (`RN-SIT-032`). |
| **`MSG-SIT-ERR-015`** | `{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}.` | Validación en Paso 2 por discrepancia o error tipográfico contra catálogo oficial (`RN-SIT-033`). |
| **`MSG-SIT-ERR-016`** | `{nombre_columna} - Este campo es obligatorio.` | Validación en Paso 2 cuando un atributo mandatorio para la entidad se encuentra vacío (`RN-SIT-034`). |
| **`MSG-SIT-ERR-017`** | `Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv).` | Validación de extensión y formato de archivo en Paso 1. |
| **`MSG-SIT-ERR-018`** | `El archivo cargado no contiene registros válidos para procesar o se encuentra vacío.` | Validación de contenido y cabeceras en Paso 1 / Paso 2. |
| **`MSG-SIT-ERR-019`** | `Estado global del sitio: revise el estado de requerimiento de alta(capa movil) la fecha de baja de sitio o reubicación` | Validación en importación masiva de Estado y Operatividad cuando la capa móvil no cumple estado de requerimiento de alta o registra reubicación (`RN-SIT-037`). |
| **`MSG-SIT-ERR-020`** | `Estado global del sitio: revise la fecha de baja de sitio en el template` | Validación en importación masiva cuando un sitio inactivo no incluye fecha de baja o cuando un sitio activo incluye fecha de baja en el archivo (`RN-SIT-037`). |
| **`MSG-SIT-ERR-021`** | `Estado global del sitio: revise la fecha de baja de sitio en el sistema` | Validación en importación masiva cuando se intenta marcar como activo un sitio que ya posee fecha de baja en base de datos (`RN-SIT-037`). |
| **`MSG-SIT-ERR-022`** | `Operatividad global del sitio: revise el estado y la operatividad del sitio` | Validación de consistencia operativa al intentar registrar un sitio inactivo en condición operativa (`RN-SIT-037`). |
| **`MSG-SIT-ERR-023`** | `El codigo unico tiene codigos unicos similares pero este codigo no es el codigo unico principal` | Validación en reversión de fecha de baja cuando el sitio posee códigos similares y no es el nodo principal con parent=true (`RN-SIT-038`). |
| **`MSG-SIT-ERR-024`** | `Revise si el codigo único ha sido reubicado` | Validación en reversión de fecha de baja cuando el código único registra un código anterior o reubicación previa (`RN-SIT-038`). |
| **`MSG-SIT-ERR-025`** | `Codigo unico anterior ya esta asociado a un codigo unico en el sistema ` | Validación anti-colisión cuando el código anterior indicado ya se encuentra enlazado a otro registro (`RN-SIT-041`). |
| **`MSG-SIT-ERR-026`** | `Codigo unico anterior repetido en la columna` | Validación de unicidad de columna en archivo para Código Anterior (`RN-SIT-041`). |
| **`MSG-SIT-ERR-027`** | `Codigo unico es el mismo que el codigo unico anterior, porfavor corrija` | Validación de autorreferencia impidiendo que el código único procesado sea idéntico al código anterior (`RN-SIT-041`). |
| **`MSG-SIT-ERR-028`** | `Codigo unico reubicado ya esta asociado a un codigo unico anterior en el sistema ` | Validación anti-colisión cuando el código reubicado indicado ya se encuentra enlazado a otro registro (`RN-SIT-041`). |
| **`MSG-SIT-ERR-029`** | `Codigo unico reubicado repetido en la columna` | Validación de unicidad de columna en archivo para Código Reubicado (`RN-SIT-041`). |
| **`MSG-SIT-ERR-030`** | `Codigo unico es el mismo que el codigo unico reubicado, porfavor corrija` | Validación de autorreferencia impidiendo que el código único procesado sea idéntico al código reubicado (`RN-SIT-041`). |
| **`MSG-SIT-ERR-031`** | `Codigo seguimiento - No procesado ya que no existe el codigo de seguimiento` | Validación en Fecha Master Plan cuando el código de seguimiento BYS no existe en el sistema (`RN-SIT-042`). |
| **`MSG-SIT-ERR-032`** | `El valor de latitud no es correcto, porfavor revise: {latitud_value}` | Validación en importación masiva de ubicación cuando la latitud contiene caracteres inválidos o formato no numérico (`RN-SIT-043`). |
| **`MSG-SIT-ERR-033`** | `El campo latitud debe tener el formato correcto (ejemplo: -14.958982).` | Validación sintáctica de formato decimal con punto para latitud en plantilla de ubicación (`RN-SIT-043`). |
| **`MSG-SIT-ERR-034`** | `El valor de longitud no es correcto, porfavor revise: {longitud_value}` | Validación en importación masiva de ubicación cuando la longitud contiene caracteres inválidos o formato no numérico (`RN-SIT-043`). |
| **`MSG-SIT-ERR-035`** | `El campo longitud debe tener el formato correcto (ejemplo: -14.958982).` | Validación sintáctica de formato decimal con punto para longitud en plantilla de ubicación (`RN-SIT-043`). |
| **`MSG-SIT-ERR-036`** | `El valor de msnm no es correcto, porfavor revise: {msnm_value}` | Validación de formato numérico de altitud (m.s.n.m.) en plantilla de ubicación (`RN-SIT-043`). |
| **`MSG-SIT-ERR-037`** | `No existe la provincia para ese departamento, porfavor verifique` | Validación jerárquica de ubigeo cuando la provincia no pertenece al departamento especificado (`RN-SIT-044`). |
| **`MSG-SIT-ERR-038`** | `No existe el distrito para esa provincia, porfavor verifique ` | Validación jerárquica de ubigeo cuando el distrito no pertenece a la provincia especificada (`RN-SIT-044`). |
| **`MSG-SIT-ERR-039`** | `No existe el centro poblado para ese distrito, porfavor verifique ` | Validación jerárquica de ubigeo cuando el centro poblado no pertenece al distrito especificado (`RN-SIT-044`). |
| **`MSG-SIT-ERR-040`** | `Fecha inspección - El valor de fecha no es correcto: {inspectiondate_value}` | Validación de formato y rango temporal (1990 hasta la fecha actual) en fecha de inspección técnica (`RN-SIT-046`). |
| **`MSG-SIT-ERR-041`** | `El código único no existe en el inventario activo de sitios.` | Validación en importación masiva cuando el código único no existe en el catálogo activo de inventario (`RN-SIT-032`). |
| **`MSG-SIT-ERR-042`** | `Monto de renta inválido: Para contratos con renta, el monto debe ser un valor numérico mayor a cero.` | Validación económica en contratos con renta exigiendo canon numérico positivo mayor a 0 (`RN-SIT-050`). |
| **`MSG-SIT-ERR-043`** | `Moneda requerida: Debe seleccionar un tipo de moneda válido (PEN o USD) para contratos con renta.` | Validación de obligatoriedad y soporte de divisa autorizada en contratos con renta (`RN-SIT-050`). |
| **`MSG-SIT-ERR-044`** | `Inconsistencia de fechas: La fecha de fin de contrato debe ser posterior a la fecha de inicio de contrato.` | Validación cronológica en contratos donde la fecha de término debe superar a la de inicio (`RN-SIT-049`). |
| **`MSG-SIT-ERR-045`** | `Fecha inválida: El formato de fecha debe ser DD/MM/YYYY y no puede ser anterior al año 1990.` | Validación de formato calendario y umbral histórico mínimo en fechas contractuales (`RN-SIT-049`). |
| **`MSG-SIT-ERR-046`** | `Razón social no encontrada: El arrendador ingresado no coincide con el catálogo oficial de empresas homologadas.` | Validación de concordancia estricta contra catálogo oficial de empresas de infraestructura (`RN-SIT-052`). |
| **`MSG-SIT-ERR-047`** | `Disolución contractual inválida: El tipo de plazo seleccionado no pertenece al catálogo autorizado.` | Validación de catálogo de términos de disolución y régimen de penalidad (`RN-SIT-053`). |
| **`MSG-SIT-ERR-048`** | `Clasificación de tercero no permitida: Debe seleccionar una categoría válida (Persona Natural, Persona Jurídica, Comunidad, etc.).` | Validación de catálogo sobre la categoría jurídica del titular o arrendador (`RN-SIT-052`). |
| **`MSG-SIT-ERR-049`** | `No se pudo procesar la solicitud: El sitio seleccionado no permite actualización masiva en este estado operativo.` | Restricción operativa por estado del sitio o perfil RBAC insuficiente para la casuística (`RN-SIT-055`). |
| **`MSG-SIT-ERR-050`** | `No existen estaciones registradas para este código único en el inventario.` | Validación en Paso 2 cuando el Código Único no cuenta con estaciones celulares activas asociadas en su inventario (`RN-SIT-056`). |
| **`MSG-SIT-ERR-051`** | `Fecha puesta en servicio no corresponde con el estado de requerimiento de alta: Para estado Finalizado Implementación la fecha es obligatoria.` | Validación en Paso 2 para casuística Leyenda de Estación cuando se marca 'Finalizado Implementación' sin ingresar Fecha PES (`RN-SIT-057`). |
| **`MSG-SIT-ERR-052`** | `Inconsistencia de ciclo de vida: La fecha puesta en servicio no corresponde a un estado Trunco.` | Validación en Paso 2 cuando se ingresa Fecha PES en un requerimiento con estado Trunco (`RN-SIT-058`). |
| **`MSG-SIT-ERR-053`** | `El código único tiene registrado una Fecha puesta en servicio, por favor verifique antes de truncar el sitio.` | Validación en Paso 2 cuando se intenta asignar estado Trunco a un sitio que ya cuenta con Fecha PES previa en inventario (`RN-SIT-058`). |
| **`MSG-SIT-ERR-054`** | `El código único tiene registrado una Fecha trunco, por favor verifique antes de finalizar la implementación.` | Validación en Paso 2 cuando se intenta finalizar implementación de un sitio que posee Fecha Trunco previa o en archivo (`RN-SIT-057`). |
| **`MSG-SIT-ERR-055`** | `El código único tiene registrado una fecha de Baja de Site (global), por favor verifique.` | Validación en Paso 2 cuando se intenta truncar un sitio que ya cuenta con una Fecha de Baja Global formal registrada en inventario (`RN-SIT-059`). |
| **`MSG-SIT-ERR-056`** | `Fecha trunco requerida: Debe consignar una fecha válida de trunco para este estado.` | Validación en Paso 2 cuando se selecciona un estado Trunco sin proporcionar una fecha válida (`RN-SIT-058`). |
| **`MSG-SIT-ERR-057`** | `Fecha puesta en servicio inválida: Debe cumplir el formato DD/MM/YYYY y ser una fecha calendario válida.` | Validación sintáctica de fecha en columna Fecha Puesta en Servicio (PES) (`RN-SIT-057`). |
| **`MSG-SIT-ERR-058`** | `Fecha de inspección inválida: La fecha no puede ser futura ni anterior al año 1990.` | Validación temporal de fecha de inspección técnica en importación masiva (`RN-SIT-061`). |
| **`MSG-SIT-ERR-059`** | `Tipo de inspección requerido: Debe seleccionar un tipo de inspección homologado.` | Validación de obligatoriedad y catálogo del tipo de inspección técnica al actualizar hitos de despliegue (`RN-SIT-061`). |
| **`MSG-SIT-ERR-060`** | `Inconsistencia de hito: No se permite registrar Fecha Puesta en Servicio ni Fecha Trunco para estados de despliegue iniciales o en curso.` | Validación en Paso 2 cuando se consigna fecha PES o Trunco en estados no terminales (`RN-SIT-060`). |
| **`MSG-SIT-ERR-061`** | `El código único {codigo_seleccionado} ya pertenece a otro grupo de códigos similares y no puede ser seleccionado.` | Validación al intentar agregar un código que ya pertenece a otro grupo de similares preexistente (`RN-SIT-064`). |
| **`MSG-SIT-ERR-062`** | `No es posible vincular el mismo código que se encuentra en edición.` | Validación anti-autorreferencia que impide asociar un código consigo mismo (`RN-SIT-063`). |
| **`MSG-SIT-ERR-063`** | `Debe seleccionar al menos un código similar si la opción 'Código único similar' está habilitada.` | Validación de obligatoriedad al activar el toggle de similares sin seleccionar ningún código (`RN-SIT-071`). |
| **`MSG-SIT-ERR-064`** | `Debe seleccionar un código único anterior válido si la opción de reubicación está habilitada.` | Validación de obligatoriedad condicional al activar el switch Reubicación sin seleccionar código anterior (`RN-SIT-072`). |
| **`MSG-SIT-ERR-065`** | `El código único anterior seleccionado no puede ser igual al código único en edición.` | Validación anti-autorreferencia en el selector de código anterior (`RN-SIT-073`). |
| **`MSG-SIT-ERR-066`** | `El código único anterior {codigo_anterior} ya se encuentra registrado como sitio anterior de otra reubicación en el sistema.` | Validación anti-colisión impidiendo reutilizar un código anterior ya reubicado (`RN-SIT-074`). |
| **`MSG-SIT-ERR-067`** | `No se pudo actualizar el estado del código anterior {codigo_anterior}. La operación fue revertida.` | Error de atomicidad transaccional al fallar la actualización en cascada del código anterior (`RN-SIT-075`). |
| **`MSG-SIT-ERR-068`** | `Ocurrió un error al generar el archivo de reporte. Por favor, intente nuevamente o refine sus filtros de búsqueda.` | Falla en procesamiento o streaming durante la exportación masiva de Códigos Únicos (`RN-SIT-082`). |
| **`MSG-SIT-ERR-069`** | `No cuenta con permisos suficientes para acceder al inventario de celdas.` | Control de acceso RBAC denegado para el módulo Cell Inventory (`RN-SIT-084`). |
| **`MSG-SIT-ERR-070`** | `La celda con código {codigo_celda} no existe o no se encuentra disponible.` | Error al consultar celda inexistente para edición o historial de modificaciones (`RN-SIT-089`, `RN-SIT-090`). |
| **`MSG-SIT-ERR-071`** | `Ocurrió un error al generar la exportación del reporte de celdas. Por favor, intente nuevamente.` | Falla en procesamiento o streaming durante la exportación técnica de celdas en CSV (`RN-SIT-088`). |
| **`MSG-SIT-ERR-072`** | `Ocurrió un error al generar el reporte geográfico de celdas. Por favor, intente nuevamente.` | Falla en procesamiento o streaming durante la exportación geográfica de celdas en CSV (`RN-SIT-088`). |
| **`MSG-SIT-ERR-073`** | `El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto.` | Validación de carga de archivo en el Paso 1 del importador masivo (`RN-SIT-092`). |
| **`MSG-SIT-ERR-074`** | `El formato es inválido o carece de fila de encabezados. Asegúrese de cargar un CSV separado por comas.` | Validación de formato y cabeceras en el Paso 1 (`RN-SIT-092`). |
| **`MSG-SIT-ERR-075`** | `{nombre_columna} - El valor excede el rango numérico permitido.` | Validación tipológica en la importación masiva (`RN-SIT-096`). |
| **`MSG-SIT-ERR-076`** | `{nombre_columna} - La longitud de texto excede el máximo permitido.` | Validación de longitud máxima en importación masiva (`RN-SIT-096`). |
| **`MSG-SIT-ERR-077`** | `El identificador base (Código Único / Código de Celda) no existe en la base de datos.` | Validación de preexistencia en operaciones de importación masiva (`RN-SIT-094`). |
| **`MSG-SIT-ERR-078`** | `Celda no encontrada: {codigo_celda} no existe en inventario.` | Validación de preexistencia específica para la opción de edición masiva de celdas (`RN-SIT-107`). |
| **`MSG-SIT-ERR-079`** | `{nombre_campo}: Valor no permitido: {valor_ingresado} (Se esperaba valor numérico).` | Error de validación de tipo de dato numérico en carga masiva de sectores (`RN-SIT-109`). |
| **`MSG-SIT-ERR-080`** | `Sector Lógico: El sector lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo.` | Rechazo de vaciado (null) en atributo condicionado por tecnología (`RN-SIT-110`). |
| **`MSG-SIT-ERR-081`** | `Banda Frecuencia: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error por valor inexistente en catálogo de Bandas (`RN-SIT-111`). |
| **`MSG-SIT-ERR-082`** | `Portadora: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error por valor inexistente en catálogo de Portadoras (`RN-SIT-111`). |
| **`MSG-SIT-ERR-083`** | `Portadora: La portadora es obligatoria para celdas UMTS y no puede ser nula.` | Rechazo de vaciado condicionado por la tecnología UMTS (`RN-SIT-112`). |
| **`MSG-SIT-ERR-084`** | `{nombre_campo}: Valor fuera de rango permitido ({rango}): {valor_ingresado}` | Error de validación de límites operativos paramétricos (`RN-SIT-115`). |
| **`MSG-SIT-ERR-085`** | `{nombre_campo}: Valor no permitido: {valor_ingresado} (Debe ser un valor numérico positivo).` | Validación estricta para Azimuth y campos enteros positivos (`RN-SIT-115`, `RN-SIT-116`). |
| **`MSG-SIT-ERR-086`** | `{nombre_campo}: Se esperaba un valor numérico entero y se recibió: {valor_ingresado}` | Validación de tipo estricta para IDs lógicos como EUTRAN o Cell ID (`RN-SIT-116`). |
| **`MSG-SIT-ERR-087`** | `Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error por valor inexistente en catálogo de Modelos de Jumper (`RN-SIT-119`). |
| **`MSG-SIT-ERR-088`** | `Pérdida Conector: Valor fuera de rango permitido (-999.99 a 999.99): {valor}` | Error de límite operativo para pérdida de conector (`RN-SIT-122`). |
| **`MSG-SIT-ERR-089`** | `Pérdida Conector: Se esperaba un valor numérico decimal y se recibió: {valor}` | Error de tipo de dato para pérdida de conector (`RN-SIT-122`). |
| **`MSG-SIT-ERR-090`** | `Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error por estado de servicio inexistente en catálogo (`RN-SIT-125`). |
| **`MSG-SIT-ERR-091`** | `Fecha Creacion: Valor no permitido o fecha inválida: {valor} (Se espera formato DD/MM/AAAA)` | Error de formato en fecha operacional (`RN-SIT-126`). |
| **`MSG-SIT-ERR-092`** | `Estado Servicio: No se permite vaciar el estado de servicio de la celda.` | Intento de anular un estado obligatorio (`RN-SIT-127`). |
| **`MSG-SIT-ERR-093`** | `Código Cruce: Longitud excedida (máx. 31 caracteres): {valor}` | Error de límite de caracteres en código de cruce (`RN-SIT-129`). |
| **`MSG-SIT-ERR-094`** | `Modelo Antena: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error por antena no homologada en catálogo (`RN-SIT-131`). |
| **`MSG-SIT-ERR-095`** | `Modelo Antena: El campo es obligatorio para la celda y no admite valor nulo.` | Intento de vaciar un modelo técnico crítico (`RN-SIT-132`). |
| **`MSG-SIT-ERR-096`** | `Nombre Nodo: Longitud excedida (máx. 127 caracteres): {valor}` | Error de límite de caracteres en nombre de nodo (`RN-SIT-134`). |
| **`MSG-SIT-ERR-097`** | `Nombre Nodo: No se permite vaciar el nombre del nodo.` | Intento de anular un campo obligatorio (`RN-SIT-135`). |
| **`MSG-SIT-ERR-098`** | `Tecnología: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error de validación de catálogo en tecnología (`RN-SIT-137`). |
| **`MSG-SIT-ERR-099`** | `Controlador: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error de validación de catálogo en controlador (`RN-SIT-137`). |
| **`MSG-SIT-ERR-100`** | `Tecnología: No se permite vaciar la tecnología de la celda.` | Intento de anular tecnología (`RN-SIT-138`). |
| **`MSG-SIT-ERR-101`** | `LAC/TAC: Valor fuera de rango permitido (-9999.99 a 9999.99): {valor}` | Error de rango en LAC/TAC (`RN-SIT-140`). |
| **`MSG-SIT-ERR-102`** | `Potencia: Valor fuera de rango permitido (-999.99 a 999.99): {valor}` | Error de rango en Potencia (`RN-SIT-141`). |
| **`MSG-SIT-ERR-103`** | `Enode B: Se esperaba un valor numérico entero y se recibió: {valor}` | Error de tipo en eNodeB (`RN-SIT-142`). |
| **`MSG-SIT-ERR-104`** | `Enode B: No se permite vaciar el identificador eNodeB para celdas de tecnología LTE.` | Intento de anular eNodeB en LTE (`RN-SIT-144`). |
| **`MSG-SIT-ERR-105`** | `Modelo Equipo: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error de validación de catálogo en Modelo Equipo (`RN-SIT-145`). |
| **`MSG-SIT-ERR-106`** | `Modelo Equipo: No se permite vaciar el modelo de equipo de la celda.` | Intento de anular Modelo Equipo (`RN-SIT-146`). |
| **`MSG-SIT-ERR-107`** | `ARFCN: Longitud excedida (máx. 200 caracteres): {valor}` | Error de límite de caracteres en ARFCN (`RN-SIT-148`). |
| **`MSG-SIT-ERR-110`** | `Celda: El identificador de la celda es obligatorio y no puede ser nulo.` | Intento de eliminación con código nulo. |
| **`MSG-SIT-ERR-111`** | `{campo}: El campo es obligatorio y no puede ser nulo.` | Campo requerido vacío en maestro de frecuencias. |
| **`MSG-SIT-ERR-112`** | `Frecuencia Inferior: La frecuencia inferior ({inf}) no puede ser mayor o igual a la frecuencia superior ({sup}).` | Inconsistencia de rango de frecuencias (`RN-SIT-158`). |
| **`MSG-SIT-ERR-113`** | `{campo}: Valor fuera de rango permitido (-9999.99 a 9999.99): {valor}` | Valor numérico fuera de rango técnico. |
| **`MSG-SIT-ERR-108`** | `Subtipo (EBC): El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error de validación de catálogo en Subtipo EBC (`RN-SIT-151`). |
| **`MSG-SIT-ERR-109`** | `Subtipo (EBC): No se permite vaciar el subtipo EBC de la celda.` | Intento de anular Subtipo EBC (`RN-SIT-152`). |
| **`MSG-SIT-ERR-114`** | `No cuenta con los permisos necesarios para modificar esta celda.` | Control de acceso y autorización RBAC al intentar editar una celda sin permiso (`RN-SIT-161`, homologa `MSG-ERR-CEL-001`). |
| **`MSG-SIT-ERR-115`** | `Los campos marcados con asterisco (*) son obligatorios. Por favor verifique la información.` | Validación de obligatoriedad de campos mandatorios en formulario modal (`RN-SIT-165`, homologa `MSG-ERR-CEL-002`). |
| **`MSG-SIT-ERR-116`** | `El valor ingresado en {nombre_campo} debe ser un valor numérico válido.` | Validación de formato y tipo de dato numérico en parámetros técnicos (`RN-SIT-164`, homologa `MSG-ERR-CEL-003`). |
| **`MSG-SIT-ERR-117`** | `El código único o catálogo seleccionado no se encuentra activo en el inventario.` | Validación de integridad referencial contra Código Único y catálogos maestros (`RN-SIT-162`, `RN-SIT-163`, homologa `MSG-ERR-CEL-004`). |
| **`MSG-SIT-ERR-118`** | `El valor de Azimut debe encontrarse en el rango de 0 a 360 grados.` | Validación de rango operativo angular para el campo Azimuth (`RN-SIT-164`, homologa `MSG-ERR-CEL-005`). |
| **`MSG-SIT-ERR-119`** | `Ocurrió un error al obtener el historial de auditoría de la celda. Por favor, intente nuevamente.` | Falla en consulta o recuperación de eventos de auditoría de la celda (`RN-SIT-170`, homologa `MSG-ERR-050`). |
| **`MSG-SIT-ERR-120`** | `El formato de la fecha seleccionada no es válido.` | Validación de formato en selector de fecha de filtro de auditoría (`RN-SIT-173`, homologa `MSG-ERR-051`). |
| **`MSG-SIT-ERR-121`** | `No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas.` | Control de acceso y autorización RBAC para visualizar el log de auditoría (`RN-SIT-168`, homologa `MSG-ERR-403`). |
| **`MSG-SIT-ERR-122`** | `No fue posible generar el archivo por streaming. Intente nuevamente en unos minutos.` | Error durante la generación en streaming o desconexión HTTP al descargar reportes de celdas (`RN-SIT-176`, homologa `MSG-ERR-001`). |
| **`MSG-SIT-ERR-123`** | `No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory.` | Control de acceso y autorización RBAC para la exportación de celdas (`RN-SIT-178`, homologa `RN-CELL-005`). |
| **`MSG-SIT-ERR-124`** | `El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente.` | Notificación de error cuando la URL prefirmada ha caducado (`RN-SIT-181`, homologa `MSG-ERR-020`). |
| **`MSG-SIT-ERR-125`** | `El reporte solicitado se encuentra en proceso de sincronización o no está disponible.` | Notificación cuando el snapshot no fue generado, se encuentra en ejecución o falló en batch (`RN-SIT-183`, homologa `MSG-ERR-021`). |
| **`MSG-SIT-ERR-126`** | `No cuenta con los permisos necesarios para acceder al repositorio de reportes históricos.` | Control de acceso RBAC denegado para consultar o descargar desde Repositorio Reportes (`RN-SIT-184`). |
| **`MSG-SIT-ERR-127`** | `El rango de fechas seleccionado es inválido. La fecha inicial no puede ser posterior a la fecha final.` | Validación cronológica en el selector de rango de fechas de filtro en Repositorio Reportes. |
| **`MSG-SIT-ERR-128`** | `No cuenta con los permisos necesarios para visualizar el catálogo de modelos de antenas.` | Control de acceso y autorización RBAC para el módulo de modelos de antenas (`RN-SIT-185`). |
| **`MSG-SIT-ERR-129`** | `Ocurrió un error al consultar las frecuencias técnicas del modelo de antena {modelo_nombre}. Por favor, intente nuevamente.` | Falla en consulta asíncrona de frecuencias en modal secundario (`RN-SIT-188`). |
| **`MSG-SIT-ERR-130`** | `El nombre es requerido` | Validación en línea de formulario cuando el campo Nombre se encuentra vacío al intentar guardar (`RN-SIT-191`, homologa `MSG-VAL-001`). |
| **`MSG-SIT-ERR-131`** | `El proveedor es requerido` | Validación en línea de formulario cuando no se selecciona ningún proveedor de la lista desplegable (`RN-SIT-191`, homologa `MSG-VAL-002`). |
| **`MSG-SIT-ERR-132`** | `El tipo es requerido` | Validación en línea de formulario cuando no se selecciona ningún tipo de antena en el desplegable (`RN-SIT-191`, homologa `MSG-VAL-003`). |
| **`MSG-SIT-ERR-133`** | `Ingrese un valor numérico válido` | Validación en línea cuando un parámetro de radiofrecuencia (frecuencias, haces o ganancias) está vacío o contiene caracteres inválidos (`RN-SIT-193`, homologa `MSG-VAL-004`). |
| **`MSG-SIT-ERR-134`** | `Debe registrar al menos un rango de frecuencias para el modelo de antena.` | Validación de cardinalidad mínima al intentar persistir un modelo sin filas de frecuencia (`RN-SIT-192`, homologa `MSG-VAL-005`). |
| **`MSG-SIT-ERR-135`** | `La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior.` | Validación de coherencia física en el rango de frecuencias por fila (`RN-SIT-194`, homologa `MSG-VAL-006`). |
| **`MSG-SIT-ERR-136`** | `La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi.` | Validación de coherencia técnica entre las cotas de ganancia dBi por fila (`RN-SIT-194`, homologa `MSG-VAL-007`). |
| **`MSG-SIT-ERR-137`** | `Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}.` | Rechazo por colisión de unicidad al intentar crear un modelo con nombre preexistente (`RN-SIT-195`, homologa `MSG-ERR-002`). |
| **`MSG-SIT-ERR-138`** | `Error al registrar el modelo de antena. Verifique los datos o intente nuevamente.` | Notificación de error transaccional o falla de backend al intentar guardar el modelo (`RN-SIT-196`, homologa `MSG-ERR-001`). |
| **`MSG-SIT-ERR-139`** | `No cuenta con los permisos necesarios para crear modelos de antenas.` | Control de acceso y autorización RBAC denegado para el registro de nuevos modelos (`RN-SIT-190`). |
| **`MSG-SIT-ERR-140`** | `No cuenta con los permisos necesarios para editar modelos de antenas.` | Control de acceso y autorización RBAC denegado para la modificación de modelos de antena (`RN-SIT-197`). |
| **`MSG-SIT-ERR-141`** | `No se encontró el modelo de antena especificado para edición o fue dado de baja.` | Validación de existencia al intentar cargar o editar un modelo inexistente en base de datos (`RN-SIT-198`). |
| **`MSG-SIT-ERR-142`** | `No es posible eliminar la frecuencia porque se encuentra asignada a celdas operativas activas en el inventario.` | Validación de integridad referencial al intentar eliminar una fila de frecuencia en uso por celdas (`RN-SIT-204`). |
| **`MSG-SIT-ERR-143`** | `Ocurrió un error al actualizar el modelo de antena. Intente nuevamente.` | Notificación de error transaccional o fallo de backend al actualizar el modelo y sus frecuencias (`RN-SIT-205`). |
| **`MSG-SIT-ERR-144`** | `No cuenta con los permisos necesarios para acceder al catálogo de controladores.` | Control de acceso y autorización RBAC para el módulo de controladores (`RN-SIT-206`). |
| **`MSG-SIT-ERR-145`** | `No cuenta con los permisos necesarios para crear controladores.` | Control de acceso y autorización RBAC denegado al intentar dar de alta un nuevo controlador (`RN-SIT-206`). |
| **`MSG-SIT-ERR-146`** | `No cuenta con los permisos necesarios para editar controladores.` | Control de acceso y autorización RBAC denegado al accionar la edición de un controlador (`RN-SIT-206`). |
| **`MSG-SIT-ERR-147`** | `No fue posible cargar el catálogo de controladores. Por favor, verifique su conexión o intente nuevamente más tarde.` | Error general de consulta asíncrona o caída de microservicio (`RN-SIT-208`). |
| **`MSG-SIT-ERR-148`** | `El término de búsqueda contiene caracteres no válidos.` | Validación sintáctica ante caracteres o patrones inseguros en campo de búsqueda (`RN-SIT-207`). |
| **`MSG-SIT-ERR-149`** | `El nombre del controlador es obligatorio.` | Validación en línea al intentar guardar filas de controlador vacías o compuestas solo por espacios (`RN-SIT-212`, homologa `MSG-VAL-001`). |
| **`MSG-SIT-ERR-150`** | `No puede ingresar nombres de controladores duplicados en el mismo registro.` | Validación preventiva en cliente ante nombres repetidos entre las filas del modal dinámico (`RN-SIT-214`, homologa `MSG-VAL-002`). |
| **`MSG-SIT-ERR-151`** | `El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema.` | Rechazo por colisión de unicidad global al existir previamente el controlador en la base de datos (`RN-SIT-215`, homologa `MSG-ERR-001`). |
| **`MSG-SIT-ERR-152`** | `Ocurrió un error inesperado al intentar guardar los controladores. Por favor, intente nuevamente.` | Notificación de error transaccional de persistencia o fallo general del servicio backend (`RN-SIT-217`, homologa `MSG-ERR-002`). |
| **`MSG-SIT-ERR-153`** | `El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos).` | Validación de longitud máxima o caracteres no autorizados en nombre de controlador (`RN-SIT-216`). |
| **`MSG-SIT-ERR-154`** | `Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente.` | Notificación de error transaccional de persistencia o fallo general del servicio backend en edición (`RN-SIT-221`, homologa `MSG-ERR-002`). |

### 3.3 Mensajes de Confirmación Modal (`MSG-SIT-CNF`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SIT-CNF-001`** | `¿Está seguro de que desea salir? Se perderán los datos no guardados en el formulario.` | Modal de confirmación al presionar "CANCELAR" o el botón de cierre con cambios sin persistir. |
| **`MSG-SIT-CNF-002`** | `¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario.` | Diálogo modal previo a la ejecución y persistencia de los registros validados con estado OK en Paso 3. |
| **`MSG-SIT-CNF-003`** | `¿Está seguro de guardar la configuración de códigos similares? Al definir este código como Principal, los demás códigos del grupo pasarán automáticamente a estado Inactivo e Inoperativo.` | Diálogo modal de confirmación antes de persistir cambios al definir un código como Principal con códigos similares (`RN-SIT-066`). |
| **`MSG-SIT-CNF-004`** | `¿Está seguro de asociar el código único {codigo_anterior} como sitio anterior reubicado? Esta acción cambiará automáticamente su estado a Inactivo e Inoperativo.` | Diálogo modal de confirmación antes de persistir cambios de reubicación con impacto sobre el sitio anterior (`RN-SIT-075`). |
| **`MSG-SIT-CNF-005`** | `¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados.` | Diálogo modal de alerta y confirmación interactiva al apagar el switch de códigos similares para un sitio agrupado (`RN-SIT-083`). |
| **`MSG-SIT-CNF-006`** | `¿Está seguro de que desea salir? Se perderán las modificaciones no guardadas en el modelo de antena.` | Modal de alerta y confirmación sugerido si el usuario pulsa el botón de cierre (✕) habiendo modificado datos en el formulario de edición. |
| **`MSG-SIT-CNF-007`** | `¿Está seguro de eliminar esta frecuencia técnica? Si existen celdas asociadas, verifique la continuidad de los cálculos radioeléctricos.` | Diálogo modal de confirmación antes de eliminar una fila de frecuencia técnica en el formulario de edición. |
| **`MSG-SIT-CNF-008`** | `¿Está seguro de que desea salir? Se perderán los controladores no guardados.` | Modal de alerta y confirmación interactiva al pulsar el botón de cierre (X) existiendo texto digitado en las filas (`RN-SIT-213`). |
| **`MSG-SIT-CNF-009`** | `[Descartado por definición funcional]` - `¿Está seguro de que desea salir? Se perderán las modificaciones no guardadas en el controlador.` | Modal de alerta descartado: el analista funcional confirmó que el modal se cierra directamente sin diálogo interactivo de confirmación (`RN-SIT-218`). |
| **`MSG-SIT-CNF-010`** | `¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación.` | Modal previo a ejecutar el submit de baja. |
| **`MSG-SIT-CNF-011`** | `¿Está seguro de que desea guardar los cambios de la celda {codigo_celda}?` | Modal de confirmación interactivo obligatorio previo a persistir la edición de celda individual (confirmado por definición funcional en HU-SIT-033). |

### 3.4 Mensajes informativos (`MSG-SIT-INF`)
| Código | Texto Oficial del Mensaje | Contexto de Uso |
| :--- | :--- | :--- |
| **`MSG-SIT-INF-001`** | `No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados.` | Cuando no se encontraron sitios que coincidan con los criterios de búsqueda seleccionados o exportación vacía (`RN-SIT-080`). |
| **`MSG-SIT-INF-002`** | `Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve.` | Notificación Toast inmediata al pulsar botón de exportación Excel o CSV (`RN-SIT-082`). |
| **`MSG-SIT-INF-003`** | `No se registran actividades u órdenes de trabajo asociadas a este sitio.` | Visualización en pestaña Actividades cuando no existen intervenciones históricas (homologa MSG-INF-SIT-002). |
| **`MSG-SIT-INF-004`** | `Cargando información del sitio...` | Indicador visual de progreso (spinner) durante la recuperación asíncrona de datos desde el microservicio. |
| **`MSG-SIT-INF-005`** | `Archivo procesado.` | Notificación Toast informativa al cargar y procesar la estructura del archivo en el Paso 2 del wizard. |
| **`MSG-SIT-INF-006`** | `Tabla de resultados: Cantidad de errores: {total_errores}.` | Badge resumen de conteo de errores detectados en la validación del Paso 2. |
| **`MSG-SIT-INF-007`** | `Codigo único reubicado en: {codigo_receptor}` | Microtexto informativo contextual mostrado sobre el switch Reubicación en el formulario del código único anterior (`RN-SIT-076`). |
| **`MSG-SIT-INF-008`** | `Descarga toda la data de codigos unicos en formato CSV en un archivo zip` | Tooltip informativo oficial desplegado al situar el cursor sobre la opción "Descargar CSV" (`RN-SIT-081`). |
| **`MSG-SIT-INF-009`** | `No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados.` | Cuando no se encontraron registros coincidentes en la búsqueda o exportación de celdas (`RN-SIT-085`, `RN-SIT-088`). |
| **`MSG-SIT-INF-010`** | `Se ha iniciado la generación del reporte de celdas en formato CSV. La descarga comenzará en breve.` | Notificación Toast inmediata al pulsar botón REPORTE DE CELDAS (`RN-SIT-088`). |
| **`MSG-SIT-INF-011`** | `Se ha iniciado la generación del reporte geográfico en formato CSV. La descarga comenzará en breve.` | Notificación Toast inmediata al pulsar botón REPORTE GEO (`RN-SIT-088`). |
| **`MSG-SIT-INF-012`** | `No se registran eventos de auditoría para la celda seleccionada.` | Visualización en modal/panel Ver Log cuando no existen modificaciones históricas registradas (`RN-SIT-090`). |
| **`MSG-SIT-INF-013`** | `No se encontraron registros de auditoría para la celda seleccionada con los criterios aplicados.` | Visualización en pantalla de log cuando la búsqueda con filtros o la consulta general no retorna eventos (`RN-SIT-173`, homologa `MSG-INF-050`). |
| **`MSG-SIT-INF-014`** | `Se está descargando` | Notificación Toast inmediata no intrusiva al pulsar los botones de reporte de celdas o reporte geo (`RN-SIT-177`, homologa `MSG-INF-001`). |
| **`MSG-SIT-INF-015`** | `No se encontraron respaldos históricos que coincidan con los criterios de búsqueda seleccionados.` | Visualización en la grilla de Repositorio Reportes cuando el filtro de fecha no arroja snapshots coincidentes. |
| **`MSG-SIT-INF-016`** | `Generando enlace seguro de descarga...` | Feedback visual / spinner en botón de fila mientras se negocia la Presigned URL en backend. |
| **`MSG-SIT-INF-017`** | `No se encontraron modelos de antena que coincidan con los criterios de búsqueda seleccionados.` | Visualización en grilla principal cuando los filtros no arrojan resultados (`RN-SIT-186`). |
| **`MSG-SIT-INF-018`** | `Cargando catálogo de modelos de antenas...` | Indicador visual de progreso (spinner/skeleton) en tabla principal. |
| **`MSG-SIT-INF-019`** | `Cargando tabla de frecuencias...` | Indicador visual de progreso en modal secundario de frecuencias. |
| **`MSG-SIT-INF-020`** | `No se registran frecuencias técnicas parametrizadas para este modelo de antena.` | Visualización en tabla modal cuando el modelo consultado no cuenta con registros de frecuencias (`RN-SIT-188`). |
| **`MSG-SIT-INF-021`** | `No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado.` | Visualización en el cuerpo de la grilla principal cuando la consulta con filtro no retorna controladores (`RN-SIT-207`). |
| **`MSG-SIT-INF-022`** | `Cargando catálogo de controladores...` | Indicador visual de progreso (spinner / skeleton) durante la consulta asíncrona de controladores (`RN-SIT-208`). |
| **`MSG-SIT-INF-023`** | `Cargando...` | Indicador visual de procesamiento (spinner / estado de carga) en el botón o modal durante la actualización asíncrona del controlador (`RN-SIT-221`, homologa `MSG-INF-001`). |



