---
id: HU-FIJ-034
title: "Formulario de Registro, Carga de Archivos de Sustento y Envío de Cotización Individual de Sisegos"
epic: Dominio Fija / Cotizaciones y Gestión de Obra (PO-001)
domain: fija
bounded_context: cotizaciones_oc
parent_draft: HU-FIJ-033
antecessor_stories:
  - HU-FIJ-033
successor_stories:
  - HU-FIJ-035
participants_raci:
  R: EECC / Empresa Colaboradora
  A: Gestor Integratel (Perfil 92)
  C: Gestor Quiebres (Perfil 102)
  I: Orquestador Target HubLean
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-013
  - RN-FIJ-026
status: Draft
priority: Critical
parent_epic: PO-001
master_flow: FLUJO-FIJ-MAESTRO-SISEGOS
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
---

# [INPUT BRIEF AVANZADO] HU-FIJ-034: Formulario de Registro, Carga de Archivos de Sustento y Envío de Cotización Individual de Sisegos

> **Estado del Documento:** Borrador Funcional - Ingestado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-17  
> **Macro-Proceso:** Plan Obra 2.0 -> Despliegue -> Cotización de Sisegos -> Formulario Cotización Individual (`getFormCotizacionIndividual`)  
> **Flujo Maestro:** [`maestro_sisegos.md`](../../02_contexto/flujos/fija/maestro_sisegos.md) (`FLUJO-FIJ-MAESTRO-SISEGOS`)  
> **Flujo Atómico Asociado:** [`sisegos-consultar_cotizacion.md`](../../02_contexto/flujos/fija/sisegos-consultar_cotizacion.md) (`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`)  
> **Borrador Padre:** [`HU-FIJ-033`](../HU-FIJ-033/HU-FIJ-033-input.md) (Bandeja de Cotización Individual de Sisegos)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en la transcripción de audio, capturas de pantalla de la interfaz y código fuente JavaScript (`js_form_cotizacion_individual.js`).  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros y contratos REST/OpenAPI target pendientes de definición técnica por Arquitectura.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-034` ✅ **[Dato Entregado]**
- **Título de la Historia:** Formulario de Registro, Carga de Archivos de Sustento y Envío de Cotización Individual de Sisegos ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** Plan Obra 2.0 / HubLean / Formulario `getFormCotizacionIndividual` ✅ **[Dato Entregado]**
- **Módulo Funcional:** Módulos -> Despliegue -> Cotización de Sisegos -> Formulario Cotización Individual (`getFormCotizacionIndividual?cod=CL-XXXXXX&&estado=0&&flg_principal=1`) ✅ **[Dato Entregado]**
- **Script JS legacy de Control:** `public/js/js_cotizaciones/js_form_cotizacion_individual.js` (Formulario `#formAddPlanobra`) ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Empresa Colaboradora (EECC) / Gestor Integratel ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Disponer del formulario estructurado de cotización individual para ingresar la metrología y costos de la propuesta técnica (Mano de Obra, Materiales, Obra Civil, Expediente EIA/CIRA, Adicionales Zona Rural), adjuntar los archivos de sustento (Perfil, Sisego Cotizado y Rutas KMZ hasta 40 MB cada uno), registrar comentarios operativos y procesar el envío mediante el botón "ENVIAR COTIZACION" respaldado por el formulario `#formAddPlanobra`. ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Formalizar la propuesta técnica y económica de los enlaces Sisegos B2B, garantizando que el expediente cuente con los archivos de trazabilidad y metrados requeridos antes del pase al circuito de emisión de Orden de Compra (OC). ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Al hacer clic en el ícono "Lapicito" de un registro en la Bandeja de Cotización Individual ([`HU-FIJ-033`](../HU-FIJ-033/HU-FIJ-033-input.md)), la EECC accede al formulario modular `getFormCotizacionIndividual` correspondiente al código CL (ej. `CL-480672` - Sisego Respaldo). La contrata debe ingresar los parámetros técnicos del tendido óptico, seleccionar las declaraciones de licencias (SEIA, MML, MTC, INC), especificar el desglose financiero en soles y subir los 3 archivos de sustento requeridos (Perfil, Sisego Cotizado, Rutas KMZ). El envío se confirma ejecutando las validaciones del script `js_form_cotizacion_individual.js` sobre el contenedor `#formAddPlanobra`.

- **Paso previo en la operación (✅ Entregado):**  
  El usuario selecciona una cotización en estado `PDT COTIZACIÓN` dentro de la Bandeja de Cotización Individual ([`HU-FIJ-033`](../HU-FIJ-033/HU-FIJ-033-input.md)) y presiona el ícono "Lapicito".

- **Paso posterior en la operación (✅ Entregado):**  
  Al enviar exitosamente la cotización, la obra conmuta a estado `COTIZADO` o `PDT APROBACIÓN`, actualizando el registro en la bandeja y notificando al Gestor Integratel para la validación de la propuesta económica.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Campos de Parámetros Técnicos y Metrología de Red

| Campo en Formulario | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Reglas Funcionales | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :---: |
| `TIPO RED` | Select Dropdown | Sí | Selecciona la tecnología de red (ej. `FO DEDICADA`, `GPON`, `COAXIAL`). | ✅ **[Entregado]** |
| `NODO PRINCIPAL` | Input Text | Sí | Nombre o código de la central / MDF principal. | ✅ **[Entregado]** |
| `NODO RESPALDO` | Input Text | No | Nombre o código del nodo de respaldo (en servicios redundantes). | ✅ **[Entregado]** |
| `¿EBC?` | Select Dropdown | Sí | Indica si aplica Estación Base Celular (`SI` / `NO`). | ✅ **[Entregado]** |
| `FACILIDADES DE RED` | Input Text | No | Descripción de facilidades o derivaciones de planta externa existentes. | ✅ **[Entregado]** |
| `CANTIDAD CTO` | Input Number | Sí | Número de Cajas de Terminal Óptico (CTO) a instalar. | ✅ **[Entregado]** |
| `METROS TENDIDO AÉREO` | Input Number | Sí | Metraje lineal de tendido de fibra óptica aéreo. | ✅ **[Entregado]** |
| `METROS TENDIDO SUBTERRANEO` | Input Number | Sí | Metraje lineal de tendido de fibra óptica subterráneo. | ✅ **[Entregado]** |
| `METROS NUEVA CANALIZACIÓN` | Input Number | Sí | Metros de canalización o zanja nueva a construir. | ✅ **[Entregado]** |
| `CANT. CAMARAS NUEVAS` | Input Number | Sí | Cantidad de cámaras de registro nuevas a edificar. | ✅ **[Entregado]** |
| `CANT. POSTES NUEVOS` | Input Number | Sí | Número de postes de concreto/madera nuevos a hincar. | ✅ **[Entregado]** |
| `CANT. POSTES DE APOYO` | Input Number | Sí | Número de postes de apoyo a utilizar en la ruta. | ✅ **[Entregado]** |
| `CANT. APERTURA DE CÁMARA` | Input Number | Sí | Número de roturas/aperturas de cámaras existentes. | ✅ **[Entregado]** |
| `REQUIERE SEIA` | Select Dropdown | Sí | Indica si requiere Sistema de Evaluación de Impacto Ambiental (`SI` / `NO`). | ✅ **[Entregado]** |
| `REQUIERE APROBACION MML, MTC` | Select Dropdown | Sí | Permisos municipales (MML) o del MTC (`SI` / `NO`). | ✅ **[Entregado]** |
| `REQUIERE APROBACION INC(PMA)` | Select Dropdown | Sí | Permiso del Ministerio de Cultura / CIRA / PMA (`SI` / `NO`). | ✅ **[Entregado]** |
| `DURACIÓN (DÍAS)` | Input Number | Sí | Tiempo estimado de ejecución física de la obra en días calendario. | ✅ **[Entregado]** |
| `TIPO DISEÑO` | Select Dropdown | Sí | Clasificación del estudio (ej. `Estudio Especial Gris`, `Paquetizado`). | ✅ **[Entregado]** |

### 3.2 Campos Financieros y Desglose de Costos (en Soles S/.)

| Campo en Formulario | Tipo de Control UI | ¿Obligatorio? | Comportamiento y Reglas Funcionales | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :---: |
| `COSTO OBRA CIVIL` | Input Decimal | Sí | Monto en Soles S/. estimado para obras civiles. | ✅ **[Entregado]** |
| `COSTO MATERIALES` | Input Decimal | Sí | Monto en Soles S/. correspondiente a insumos y fibra. | ✅ **[Entregado]** |
| `COSTO MANO DE OBRA` | Input Decimal | Sí | Monto en Soles S/. correspondiente a la partida de MO. | ✅ **[Entregado]** |
| `COSTO EXPEDIENTE EIA,CIRA,PMEA S/.` | Input Decimal | No | Costo por tramitación ambiental/cultural (por defecto `0`). | ✅ **[Entregado]** |
| `COSTO ADICIONALES ZONA RURAL S/.` | Input Decimal | No | Adicionales por dispersión geográfica o zona rural. | ✅ **[Entregado]** |
| `COSTO TOTAL S/.` | Input Decimal Readonly | Sí | Sumatoria automática recalculada dinámicamente en cliente por el script JS. | ✅ **[Entregado]** |

### 3.3 Archivos Adjuntos de Sustento (Máximo 40 MB por archivo)

| Campo Adjunto | Tipo de Control UI | Restricción / Tamaño | Descripción y Reglas de Negocio | Estado / Auditoría |
| :--- | :--- | :---: | :--- | :---: |
| `PERFIL` | Input File (`.pdf`, `.zip`) | Máx 40 MB | Documento de perfil técnico de la obra. | ✅ **[Entregado]** |
| `SISEGO COTIZADO` | Input File (`.pdf`, `.xlsx`) | Máx 40 MB | Formato firmado de la cotización de baremo Sisego. | ✅ **[Entregado]** |
| `RUTAS (KMZ)` | Input File (`.kmz`, `.kml`) | Máx 40 MB | Archivo georreferenciado KMZ con el trazado de la ruta. | ✅ **[Entregado]** |
| `COMENTARIO` | Textarea | No | Observaciones o notas adicionales aclaratorias de la EECC. | ✅ **[Entregado]** |

### 3.4 Botón de Acción Principal y Formulario JS

| Elemento | Identificador UI | Comportamiento y Reglas de Negocio |
| :--- | :--- | :--- |
| Formulario Principal | `#formAddPlanobra` | Contenedor HTML del formulario de cotización. |
| Controlador JS | `public/js/js_cotizaciones/js_form_cotizacion_individual.js` | Script cliente que captura el submit del form, valida los campos requeridos, verifica que los adjuntos no superen 40 MB y envía la trama mediante FormData AJAX. |
| Botón de Envío | Botón `ENVIAR COTIZACION` (`#btnGuardarCotizacion`) | Ejecuta la función de submit de `#formAddPlanobra`, mostrando spinner de carga y confirmación de envío. |

### 3.5 Tabla Inferior de Resumen del Cliente / Predio

| Columna | Descripción |
| :--- | :--- |
| `SISEGO` | Identificador del requerimiento comercial (ej. `2025-05-359071`). |
| `ID` | Código identificador interno del cliente (ej. `359071`). |
| `CLIENTE` | Razon social del cliente corporativo (ej. `CLINICA SAN PABLO S.A.C.`). |
| `DESCRIPCION` | Descripción del servicio (`ALTAS NUEVAS EN DATACENTER TEMPORAL UBICADO EN LA SEDE DEL CLIENTE...`). |
| `ACCESO CLIENTE` | Tipo de acceso (`Canalizado`, `Aéreo`). |
| `TENDIDO EXTERNO` | % de tendido externo (`Canalizado 100%`). |
| `TIPO CLIENTE` | Clasificación de edificación (`Edificio Monocliente`, `Multicliente`). |
| `NRO PISOS` | Número de pisos del predio (`1`, `5`, etc.). |
| `DEPARTAMENTO` | Departamento (`Lima`, `Arequipa`, `La Libertad`). |
| `PROVINCIA` | Provincia (`Lima`, `Trujillo`, `Arequipa`). |
| `DISTRITO` | Distrito (`SANTIAGO DE SURCO`, `SAN BORJA`, `HUAMACHUCO`). |
| `DIRECCION` | Dirección física de la sede (`AVENIDA EL POLO 789...`). |
| `PISO` | Piso específico de llegada del enlace (`1`). |

---

## 4. Reglas de Negocio Aplicables

- **`RN-GLO-001`**: Sesión activa Bearer JWT con scope de escritura de cotización.
- **`RN-GLO-002`**: Verificación de permisos de perfil EECC para editar cotización.
- **`RN-FIJ-001`**: Bloqueo de modificación si la obra ya fue aprobada por Jefatura.
- **`RN-FIJ-002`**: Auditoría obligatoria de montos de MO, MAT y adjuntos cargados.
- **`RN-FIJ-013`**: Validación de la obligatoriedad de los 3 archivos adjuntos (Perfil, Sisego Cotizado, Rutas KMZ $\le$ 40 MB).
- **`RN-FIJ-026`**: Validación de cálculo de `COSTO TOTAL S/.` en cliente y servidor.

---

## 5. Mensajería del Sistema

- **`MSG-FIJ-003`**: *"La cotización individual ha sido enviada exitosamente."*
- **`MSG-FIJ-004`**: *"El archivo adjunto supera el tamaño máximo permitido de 40 MB."*
- **`MSG-FIJ-005`**: *"Por favor complete todos los campos obligatorios de metrología y costos."*

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Evidencias Visuales:** Capturas de `FORMULARIO - CL-480672 (SISEGO RESPALDO)` y tabla resumen en `assets/`.
- **Auditoría de Brechas:**
  - ✅ **[Dato Entregado]:** 24 campos de formulario, adjuntos de 40 MB, script `#formAddPlanobra` y tabla resumen del cliente.
  - ⚠️ **[POR DEFINIR]:** Endpoint OpenAPI target `POST /api/v1/fija/sisegos/cotizacion/guardar`.

---

## 7. Criterios de Aceptación BDD (Gherkin)

```gherkin
@smoke @happy_path
Escenario: Envío exitoso del Formulario de Cotización Individual con adjuntos
  Dado que la EECC se encuentra en el Formulario de Cotización "CL-480672"
  Cuando ingresa el Tipo de Red, los metros de tendido, los costos de MO, MAT y Obra Civil
  Y adjunta los archivos "Perfil.pdf", "Sisego_Cotizado.xlsx" y "Ruta.kmz" de tamaño inferior a 40 MB
  Y presiona el botón "ENVIAR COTIZACION"
  Entonces el formulario `#formAddPlanobra` procesa la petición AJAX
  Y el sistema guarda la cotización, conmutando el estado a "COTIZADO"

@negative
Escenario: Intento de envío con archivo adjunto que excede 40 MB
  Dado que el usuario intenta adjuntar un archivo "Ruta_Gigante.kmz" de 50 MB
  Cuando selecciona el archivo en el input "RUTAS (KMZ)"
  Entonces el script "js_form_cotizacion_individual.js" bloquea la selección
  Y muestra la alerta "MSG-FIJ-004: El archivo adjunto supera el tamaño máximo permitido de 40 MB"

@validation
Escenario: Recálculo automático del costo total en soles
  Dado que el usuario modifica el "COSTO MANO DE OBRA" a S/. 1500.00 y "COSTO MATERIALES" a S/. 2500.00
  Cuando se desencadena el evento change en los controles numéricos
  Entonces el campo "COSTO TOTAL S/." se recalcula automáticamente a S/. 4000.00
```
