---
id: HU-SIT-002-funcional
title: Especificación Funcional -- Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-SIT-005
  - RN-SIT-009
  - RN-SIT-010
  - RN-SIT-011
status: Ready_for_Development
priority: Medium
---

# HU-SIT-002 -- Especificación Funcional
## Consultar Detalle de Sitio (Información Básica, Torre, Infraestructura y Actividades)

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-002`
* **Módulo:** CÓDIGOS ÚNICOS > DETALLE DE SITIO (`/uniquecodes/{codigo_unico}`)
* **Roles Autorizados:** Gestor de Operaciones, Gestor de Implementación, Administrador, Planning, Legal, Contratistas (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR`, `ROLE_ADMIN`, `ROLE_EECC`) con permiso `Visualizar Codigo Unico`.
* **Propósito:** Proveer la interfaz central de auditoría y consulta técnica consolidada de un sitio específico en modalidad de solo lectura estricto, organizando la información en cuatro pestañas reactivas: Información Básica, Torre, Propietario / Infraestructura y Actividades, garantizando segregación institucional por empresa y protección documental.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Selección de 'Ver Detalle' en grilla principal (/uniquecodes)"]) --> ValidaPermiso{"¿Tiene permiso 'Visualizar Codigo Unico'? (RN-SIT-009)"}
    
    ValidaPermiso -- "No" --> ErrorAcceso["Acceso denegado: HTTP 403 (MSG-SIT-ERR-009)"]
    ErrorAcceso --> FinError(["🔴 Fin con error"])
    
    ValidaPermiso -- "Sí" --> ValidaEmpresa{"¿Sitio pertenece a empresa del usuario? (RN-SIT-005)"}
    
    ValidaEmpresa -- "No (Contrata Ajena)" --> ErrorSegregacion["Bloqueo institucional: HTTP 403"]
    ErrorSegregacion --> FinError
    
    ValidaEmpresa -- "Sí" --> RenderFicha["Cargar Ficha Técnica en ruta /uniquecodes/{codigo_unico}"]
    RenderFicha --> TabDefecto["Activar por defecto Tab 1: 'Información Básica'"]
    
    TabDefecto --> NavegaTabs{"¿Qué pestaña selecciona el usuario?"}
    
    NavegaTabs -- "Tab 1: Información Básica" --> MuestraBasica["Datos maestros, coordenadas, badges de Estado/Operatividad y Google Maps"]
    NavegaTabs -- "Tab 2: Torre" --> MuestraTorre["Soporte estructural, tipología de torre, alturas y mimetizado"]
    NavegaTabs -- "Tab 3: Propietario" --> MuestraProp["6 Sub-bloques: Contratos, Infraestructura, Piso, Servidumbre, Suministro y E.A."]
    NavegaTabs -- "Tab 4: Actividades" --> EvaluaDoc{"¿Permiso 'Ver Documentos'? (RN-SIT-011)"}
    
    EvaluaDoc -- "Sí" --> MuestraActDoc["Actividades ('Sin datos registrados.') + Repositorio Documental"]
    EvaluaDoc -- "No" --> MuestraActBloq["Actividades ('Sin datos registrados.') + Aviso 'Usted no tiene permisos para ver esta sección'"]
    
    MuestraBasica --> RetornoGrilla["Retornar a grilla mediante breadcrumb o enlace superior"]
    MuestraTorre --> RetornoGrilla
    MuestraProp --> RetornoGrilla
    MuestraActDoc --> RetornoGrilla
    MuestraActBloq --> RetornoGrilla
    RetornoGrilla --> FinExitoso(["🔴 Fin de consulta de detalle"])
```

---

## 3. Dinámica de Pantalla y Controles de la Ficha Técnica

La ficha técnica expone una barra superior con la ruta miga de pan (*breadcrumb*) y cuatro pestañas horizontales de navegación reactiva:

### 3.1 Tab 1: 'Información Básica' (Activa por Defecto)
Agrupa la identificación toponímica, estado físico y georreferenciación del sitio:
1. **Badges de Estado Semántico:** Indicadores de solo lectura para `Estado Global` (`ACTIVO` / `INACTIVO`) y `Operatividad Global` (`OPERATIVO` / `INOPERATIVO`).
2. **Indicador de Tráfico Móvil:** Semáforo visual (verde para tráfico activo, rojo para inactivo).
3. **Toggle de Reubicación (Deshabilitado):** Indicador de si el sitio es producto de una reubicación o sustitución.
4. **Códigos de Identificación:** Código Único (ej: `TU00112`), Código Único Anterior (si aplica), Nombre de Estación (`OCONA_REEM`), Tipo de Estación (`EBC`), Código MTC y Estado Req. Alta (`Finalizado Implementacion`).
5. **Fechas Hito:** Última Fecha de Tráfico Registrado y Fecha Inicial de Puesta en Servicio (P.E.S.).
6. **Localización y Georreferenciación:** Dirección predial, Latitud decimal, Longitud decimal, Departamento, Provincia, Distrito, Centro Poblado, UBIGEO, Tipo de Zona (Urbana/Rural), M.S.N.M y enlace externo a Google Maps.

### 3.2 Tab 2: 'Torre' (Soporte Estructural)
Detalla las características físicas de la estructura soportante de antenas:
1. **Ubicación de Torre:** Clasificación de entorno (`OUTDOOR` / `INDOOR`).
2. **Clasificación de Torre:** Naturaleza del emplazamiento (`GREENFIELD`, `ROOFTOP`, `MOVIL`).
3. **Tipo de Torre:** Tipología constructiva (`Autosoportada`, `Poste`, `Mástil`, `Vientada`).
4. **Alturas:** Altura de torre (metros) y Altura de edificio soporte (metros).
5. **Mimetizado:** Indicador de si cuenta con solución estética de integración ambiental y su tipología.

### 3.3 Tab 3: 'Propietario' (Régimen Contractual y Suministros)
Estructurada en seis subsecciones de solo lectura:
1. **Términos Contractuales:** Casilla de Instalación en Vía Pública, Casilla de Instalación por Torrero y Tipo de Gerencia (`B2B`, etc.).
2. **Infraestructura:** Indicativo de Renta (`Con renta` / `Sin renta`), Razón Social del titular de la torre (`TELEFONICA DEL PERU S.A.A.`), Tipo de Adquisición (`Torrero`, `Propio`, `Tercero`), Tipo de Plazo (`Plazo forzoso`), Plazo en años/meses, Límite de días de preaviso y Fechas de inicio/fin de contrato.
3. **Piso / Terreno:** Razón social del titular registral del predio (`TORRES UNIDAS DEL PERU S.R.L.`), canon de renta, plazo contractual y vigencia.
4. **Servidumbre de Paso:** Régimen legal de servidumbre de acceso al sitio, titular del predio sirviente y vigencia.
5. **Suministro Eléctrico:** Titular del contrato eléctrico, Empresa distribuidora de energía concesionaria (`SOCIEDAD ELÉCTRICA DEL SUR OESTE S.A.`), N° de Suministro/Medidor, Opción tarifaria (`BT5B`), Subestación de cabecera y Potencia contratada en kW.
6. **Espacio Adicional (E.A.):** Canon de arrendamiento por área suplementaria, divisa pactada (`PEN` / `USD`), monto mensual y vigencias.

### 3.4 Tab 4: 'Actividades' (Registro de Actividades y Sección Documental)
Organizada en dos contenedores visuales:
1. **Registro de Actividades:** Bloque informativo de solo lectura sin grilla tabular. En el sistema legacy, al no existir eventos cargados, presenta el estado informativo oficial `"Sin datos registrados."` (`MSG-SIT-INF-003`).
2. **Documentos:** Contenedor documental protegido por control RBAC. Si el usuario cuenta con el permiso `Ver Documentos`, visualiza el repositorio; si carece del privilegio, la sección se bloquea y despliega el aviso: *"Usted no tiene permisos para ver esta sección"*.

---

## 4. Reglas de Negocio Funcionales

1. **`RN-GLO-002` (Autenticación y Sesión):** Solo usuarios debidamente autenticados pueden consultar fichas técnicas.
2. **`RN-SIT-005` (Segregación Institucional):** Usuarios de contratas externas solo pueden visualizar sitios asignados a su razón social. Intentos de acceso por manipulación de URL son rechazados con HTTP 403.
3. **`RN-SIT-009` (Modo Solo Lectura Estricto):** La ficha de consulta técnica no permite modificar valores ni alternar switches en esta pantalla. La edición se realiza exclusivamente a través del flujo formal de edición (`HU-SIT-004`).
4. **`RN-SIT-010` (Integridad de Pestañas):** Todos los códigos únicos válidos cargan sus cuatro pestañas sincronizadas. Si un bloque carece de información, presenta etiquetas indicativas (`"-"` o `"No Aplica"`) sin producir bloqueos.
5. **`RN-SIT-011` (Gobierno Documental en Actividades):** El bloque de documentos exige el permiso `Ver Documentos`. En su ausencia, el contenido permanece oculto con advertencia explicativa.

---

## 5. Catálogo de Mensajes al Usuario

* `MSG-SIT-INF-003`: *"Sin datos registrados."* (Desplegado en el visor de Registro de Actividades).
* `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para ejecutar esta acción."* (Respuesta ante token no autorizado o acceso fuera de alcance institucional).
* `MSG-ERR-SIT-002`: *"No fue posible recuperar la información del sitio solicitado. Por favor, intente nuevamente."*

---

## 6. Criterios de Aceptación Funcionales (Escenarios BDD)

### Escenario Funcional 1: Auditoría completa de ficha técnica y navegación entre pestañas
* **Dado que** el gestor hace clic en "Ver Detalle" del sitio `TU00112`
* **Cuando** la vista `/uniquecodes/TU00112` finaliza su carga
* **Entonces** la pestaña "Información Básica" muestra los datos toponímicos y operativos en modo solo lectura
* **Y** al alternar hacia "Torre", "Propietario" y "Actividades", la interfaz presenta la información estructural, contractual y de suministros correspondientes sin controles de guardado ni inputs editables (`RN-SIT-009`, `RN-SIT-010`).

### Escenario Funcional 2: Restricción en bloque de Documentos por falta de permiso
* **Dado que** un usuario sin permiso `Ver Documentos` accede a la pestaña "Actividades"
* **Cuando** inspecciona los contenedores de la pantalla
* **Entonces** el contenedor 'Registro de actividades' muestra `MSG-SIT-INF-003` ("Sin datos registrados.")
* **Y** el contenedor 'Documentos' despliega la leyenda de advertencia: *"Usted no tiene permisos para ver esta sección"* (`RN-SIT-011`).

### Escenario Funcional 3: Rechazo de visualización de sitio de otra contratista
* **Dado que** un usuario de la contratista "COBRA" intenta ingresar por URL directa a un sitio asignado a "CAM PERU"
* **Cuando** el sistema procesa la solicitud
* **Entonces** se valida la segregación por empresa (`RN-SIT-005`)
* **Y** se bloquea la navegación con código HTTP 403 y el mensaje `MSG-SIT-ERR-009`.

---

## 7. Evidencias Visuales de Referencia

* **Tab 1: Información Básica:** [`assets/consulta_detalle_sitio_tab1_informacion_basica.png`](assets/consulta_detalle_sitio_tab1_informacion_basica.png)
* **Tab 2: Torre:** [`assets/consulta_detalle_sitio_tab2_torre.png`](assets/consulta_detalle_sitio_tab2_torre.png)
* **Tab 3: Propietario (Infraestructura / Suministros):** [`assets/consulta_detalle_sitio_tab3_propietario.png`](assets/consulta_detalle_sitio_tab3_propietario.png)
* **Tab 4: Actividades y Control Documental:** [`assets/consulta_detalle_sitio_tab4_actividades.png`](assets/consulta_detalle_sitio_tab4_actividades.png)
