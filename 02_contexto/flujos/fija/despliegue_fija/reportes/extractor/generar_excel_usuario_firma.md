---
title: "Flujo de Proceso - Extractor Reporte de Usuarios Autorizados para Firma Digital de Obras"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-069"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/generar_excelUsuarioFirma"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generar_excelUsuarioFirma"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Usuarios Autorizados para Firma Digital de Obras (`/generar_excelUsuarioFirma`)

> **Identificador de Flujo:** `FL-FIJ-EXT-USUARIO-FIRMA-DIGITAL`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generar_excelUsuarioFirma`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (`getDataUsuarioFirmaDigital`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-069`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece las especificaciones funcionales, operativas y de gobernanza de datos para la generación y descarga estructurada del **Reporte de Usuarios Autorizados para Firma Digital de Obras de Red Fija** mediante la ruta `/generar_excelUsuarioFirma`.

Este proceso proporciona a las jefaturas de despliegue, auditoría operativa y supervisión de contratistas una relación consolidada y fidedigna de los profesionales autorizados para suscribir y visar digitalmente actas de recepción, liquidaciones de obra y expedientes técnicos de infraestructura fija, cruzando su asignación por subproyecto operativo, rol funcional asignado y Empresa Colaboradora (EE.CC.).

### 1.2 Alcance del Proceso
El alcance operativo comprende:
1. La consulta al repositorio central de usuarios activos con roles de validación y firma de actas vinculados a subproyectos de obra de Red Fija.
2. La consolidación de la información de identidad del usuario, denominación formal de su rol de negocio, descripción del subproyecto asignado y razón social de la contratista vinculada.
3. El ordenamiento alfabético ascendente estructurado por denominación de subproyecto para facilitar su revisión operativa.
4. La generación dinámica y descarga en streaming binario desatendido de un archivo CSV (`usuario_firma.csv`) con 4 columnas canónicas delimitadas exactamente por tabulaciones (`\t`).

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Administrador [Perfil ID: 4] | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Descarga de Usuarios de Firma** | **A / R** | C | C | C | **A** | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa (Permiso ID: 28)** | I | I | I | I | I | **A / R** |
| **3. Consulta y Consolidación de Usuarios, Roles, Subproyectos y EECC** | I | I | I | I | I | **A / R** |
| **4. Ensamblado de Cabeceras y Filas en Flujo de Salida Estructurado** | I | I | I | I | I | **A / R** |
| **5. Transmisión Inmediata de Archivo Plano al Puesto de Trabajo** | **A** | I | I | I | **A** | **R / S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Responsable final de la exactitud del proceso y de la toma de decisiones.
- **R (Responsible):** Encargado de ejecutar la operación funcional o el servicio técnico.
- **C (Consulted):** Rol consultado para clarificaciones de diseño o requerimientos.
- **I (Informed):** Rol que recibe notificación o información del resultado.
- **S (Support):** Servicio de apoyo automatizado que orquesta la infraestructura.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Privilegios de Sesión
Para ejecutar la extracción del reporte de usuarios autorizados para firma digital, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe contar con el Permiso de Seguridad `28` (Extractor General) habilitado en su perfil de seguridad activo.
3. **Existencia de Usuarios y Asignaciones Activas:** Deben existir usuarios en estado activo asignados mediante matriz de roles y validación de actas a subproyectos vigentes de Red Fija.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte analítico corresponden a:
- **Gestor de Obra [Perfil ID: 92]:** Responsable de la supervisión de proyectos de despliegue y aprobación de firmas técnicas.
- **Jefe de Obra EECC [Perfil ID: 91]:** Representante técnico de la contrata encargado de la ejecución y suscripción de actas en terreno.
- **Validador PQT [Perfil ID: 51]:** Evaluador de partidas paquetizadas y verificación de cumplimiento de obras.
- **Gestor VR [Perfil ID: 78]:** Gestor de vales de reserva de materiales asignados a proyectos.
- **Administrador [Perfil ID: 4]:** Responsable de la gobernanza de plataforma y auditoría de accesos.

### 2.3 Catálogo Maestro de Estaciones de Red Fija
En el despliegue de infraestructura de Red Fija, las obras y sus firmas digitales de actas se asocian a las estaciones técnicas oficiales homologadas en el sistema. A continuación se tabula el **Catálogo Maestro de las 28 Estaciones de Red Fija**:

| ID Estación | Denominación Oficial de Estación | Tipo de Red / Infraestructura | Tipo Jerárquico |
|:---:|:---|:---|:---|
| `1` | **DISEÑO** | Troncal / Distribución | Estación Inicial de Ingeniería |
| `2` | **COAXIAL** | Red HFC Coaxial | Estación Principal |
| `3` | **OC COAXIAL** | Obra Civil Coaxial | Estación Principal |
| `4` | **FUENTE** | Energía y Fuerza HFC | Soporte Operativo |
| `5` | **FO** | Fibra Óptica Troncal | Estación Principal |
| `6` | **OC FO** | Obra Civil Fibra Óptica | Estación Principal |
| `7` | **ENERGIA** | Climatización y Fuerza Central | Soporte Operativo |
| `8` | **MULTIPAR** | Red de Cobre Clásica | Red Conmutada Tradicional |
| `9` | **INST. TROBA** | Equipamiento Óptico / Nodos | Instalación de Distribución |
| `10` | **INTEGRACION TROBA** | Conmutación Óptica | Integración de Red |
| `11` | **PIN** | Planta Interna | Infraestructura de Central |
| `12` | **PART. OPTICA** | Elementos Pasivos Ópticos | Conectividad Óptica |
| `13` | **UM** | Última Milla de Acceso | Red Terminal de Abonado |
| `14` | **AT. CLIENTE** | Acometidas de Usuario | Atención de Clientes |
| `15` | **FO_ALIM** | FO Alimentación / Primaria | Red Óptica Primaria |
| `16` | **FO_DIST** | FO Distribución / Secundaria | Red Óptica Secundaria |
| `17` | **ODF** | Repartidor Óptico Central | Conectividad de Central |
| `18` | **RETIRO_CABLE** | Desmonte de Red Excedente | Mantenimiento y Recuperación |
| `19` | **RUTA FO** | Canalización y Tendido Óptico | Despliegue de Ruta |
| `20` | **LICENCIA** | Permisos Municipales / MTC | Gestión de Permisos |
| `21` | **ADICIONALES_EXTRA** | Partidas Adicionales de Obra | Obras Complementarias |
| `22` | **MANTENIMIENTO** | Mantenimiento Preventivo y Correctivo | Conservación de Planta |
| `23` | **RUTA COAX** | Canalización y Tendido Coaxial | Despliegue de Ruta |
| `24` | **TRANSPORTE** | Enlaces DWDM y Transporte Óptico | Red de Agregación |
| `25` | **POSTE** | Apoyos de Postería y Postes Nuevos | Soporte Aéreo de Red |
| `26` | **INFRAESTRUCTURA** | Cámaras, Canalizaciones y Ductos | Canalización Subterránea |
| `27` | **SIN TAPA** | Seguridad de Cámaras / Mantenimiento | Reparación Operativa |
| `28` | **TAPA DAÑADA** | Reparación de Infraestructura Civil | Reparación Operativa |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Invocación desde Consola Extractor
1. **Paso 1 (Acceso a la Consola de Extracción):** El operador autenticado con Permiso de Seguridad `28` navega a la consola del Módulo Extractor General (`/extrac`), donde se presentan las opciones de reportería institucional.
2. **Paso 2 (Disparo de Generación del Reporte):** En la sección de reportes operativos de firma digital, el usuario pulsa sobre la opción o enlace de descarga directa del **Reporte de Firma Digital Usuario** configurado hacia el endpoint `/generar_excelUsuarioFirma`.
3. **Paso 3 (Extracción y Cruce de Datos en Repositorio Central):** El servicio backend recibe la petición, conecta con la base de datos transaccional y ejecuta la consulta de usuarios y roles activos vinculados a subproyectos vigentes y empresas colaboradoras autorizadas para firma de actas.
4. **Paso 4 (Ensamblado y Sanitización en Flujo de Salida):** Los registros recuperados son formateados dinámicamente en el flujo de salida (`php://output`), generando la cabecera estándar de 4 columnas y traduciendo los nombres y descripciones a texto limpio delimitado por tabulaciones (`\t`).
5. **Paso 5 (Descarga Inmediata del Archivo en Navegador):** Se remite la respuesta HTTP con cabecera binaria `application/octet-stream` y nombre de archivo `usuario_firma.csv`, iniciando la descarga directa en la estación del usuario sin almacenamiento en disco servidor.

### 3.2 Manejo de Respuestas sin Registros
En caso de no registrarse usuarios configurados para firma en subproyectos activos, el servicio genera el archivo plano conteniendo únicamente la cabecera canónica de 4 columnas o notifica la ausencia de datos según corresponda.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción de Firmas "]
        A["Operador Solicita Descarga de Usuarios de Firma Digital"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos "]
        C -- "Sí: Permiso Confirmado" --> D["Consultar Usuarios, Roles, Subproyectos y EECC Activos para Firma"]
        C -- "No: Acceso Restringido" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Registros de Firma Disponibles?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Usuarios Identificados" --> F["Formatear Matriz de 4 Columnas Delimitadas por Tabulaciones"]
        F --> G["Construir Flujo Binario de Salida en Memoria"]
        G --> H["Transmitir Archivo usuario_firma.csv al Terminal del Operador"]
        H --> I["Operación de Descarga Finalizada con Éxito"]
        E -- "No: Sin Asignaciones" --> K["Descargar Archivo con Cabeceras Estándar de Control"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Supervisor de Despliegue
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant FlujoSalida as Flujo Binario de Descarga

    Operador->>Consola: Seleccionar opción Descarga Firma Digital Usuario
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/generar_excelUsuarioFirma)
    Orquestador->>Orquestador: Verificar vigencia de sesión institucional y perfil asignado
    Orquestador->>Repositorio: Consultar catálogo de usuarios, roles, subproyectos y EECC habilitados
    alt Consulta retorna asignaciones activas
        Repositorio-->>Orquestador: Retornar lista de profesionales autorizados para firma de actas
        Orquestador->>FlujoSalida: Inicializar flujo binario con cabecera de 4 columnas canónicas
        loop Por cada profesional autorizado
            Orquestador->>FlujoSalida: Escribir fila formateada (Nombre, Rol, Subproyecto, EECC) con tabulador
        end
        Orquestador->>FlujoSalida: Cerrar flujo y transmitir contenido adjunto
        Orquestador-->>Consola: Remitir stream con cabeceras de descarga (usuario_firma.csv)
        Consola-->>Operador: Proveer descarga directa del archivo en el navegador
    else Consulta sin asignaciones registradas
        Repositorio-->>Orquestador: Retornar lista vacía de registros
        Orquestador->>FlujoSalida: Emitir estructura base con cabeceras canónicas
        Orquestador-->>Consola: Transmitir archivo plano estructurado básico
        Consola-->>Operador: Entregar archivo sin registros de detalle
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Invocación y Parámetros
El flujo de extracción se activa mediante los siguientes controles operativos de la interfaz:

| Identificador Componente UI | Tipo de Control Funcional | Ubicación en Pantalla | Comportamiento y Validación |
|---|---|---|---|
| `enlace_usuario_firma` | Enlace / Botón de Acción | Tarjeta Firma Digital en Módulo Extractor | Inicia la descarga desatendida del archivo mediante llamada directa a la ruta de reporte. |
| `btn_descargar_firmas` | Botón de Descarga | Consola Central de Extracción (`/extrac`) | Dispara la llamada hacia `/generar_excelUsuarioFirma` sin parámetros requeridos de entrada. |

### 5.2 Estructura Canónica de las 4 Columnas del Archivo Generado
El archivo generado contiene exactamente las 4 columnas canónicas reales, verificadas rigurosamente en el código físico del controlador y el modelo:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `NOMBRE` | Nombre del usuario autorizado (`nombreUsuario`) | Texto en mayúsculas | Denominación completa y oficial del usuario registrado con atribuciones de firma digital. |
| 2 | `ROL` | Descripción del rol asignado (`rolDesc`) | Texto | Cargo o función operativa asignada al usuario dentro del flujo de liquidación y control. |
| 3 | `SUBPROYECTO` | Nombre del subproyecto (`subproyectoDesc`) | Texto | Subproyecto específico de Red Fija sobre el cual el usuario se encuentra facultado para firmar actas. |
| 4 | `EECC` | Razón social de la contratista (`empresaColabDesc`) | Texto | Nombre de la Empresa Colaboradora a la que pertenece el usuario o la entidad responsable. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado en bitácora. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin usuarios asignados a subproyectos | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Genera el archivo plano con cabeceras de control o emite advertencia de ausencia de registros. | "No se han encontrado registros de usuarios autorizados para firma digital." |
| Falla al inicializar el flujo binario de salida en el servidor | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Interrumpe el flujo y reporta la anomalía de procesamiento en el servidor de aplicaciones. | "Error interno, al crear archivo" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda asignación de usuarios y roles para firma de actas digitales se vincula obligatoriamente a subproyectos y obras que cuenten con codificación oficial de Itemplan y estados operativos consistentes.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** La información de usuarios autorizados para suscripción digital de actas sirve como insumo de auditoría cruzada frente a los disparos automáticos hacia sistemas de gestión de contratistas, plataformas de automatización y emisión de órdenes de compra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte de Usuarios Autorizados para Firma Digital [HU-FIJ-069]
* **Propósito Operativo:** Brindar a los auditores, jefaturas de despliegue y coordinadores de obra un mecanismo consolidado para descargar la relación completa de profesionales y supervisores habilitados para firmar digitalmente expedientes y actas de obra en Red Fija.
* **Criterios de Entrada:** Invocación del endpoint `/generar_excelUsuarioFirma` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor General (Permiso de Seguridad `28`).
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión institucional y las facultades del operador.
  2. Consultar el repositorio central consolidando la información de usuarios activos con roles de validación de actas cruzados con subproyectos vigentes y empresas colaboradoras.
  3. Ordenar alfabéticamente los registros por la denominación de subproyecto (`subproyectoDesc ASC`).
  4. Configurar las cabeceras binarias de descarga (`Content-Type: application/octet-stream`, `filename="usuario_firma.csv"`).
  5. Escribir en el flujo de salida la cabecera canónica de 4 columnas (`NOMBRE`, `ROL`, `SUBPROYECTO`, `EECC`) separadas por tabulador (`\t`).
  6. Procesar secuencialmente cada registro convirtiendo cadenas a formato limpio y emitiendo los datos delimitados por tabulaciones.
  7. Cerrar el flujo de transmisión y entregar el archivo directamente al navegador del usuario.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `usuario_firma.csv` en la estación de trabajo del operador, garantizando auditoría inmediata de los responsables autorizados para firma de obras.
* 📌 *Traza Legacy de Verificación:* Endpoint `/generar_excelUsuarioFirma` asociado al método `generar_excelUsuarioFirma` en `controllers/cf_extractor/C_extractor.php`, consultando `M_extractor->getDataUsuarioFirmaDigital()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Auditoría y Certificación de Liquidaciones:** Validación de autenticidad y competencia del personal técnico que suscribe las actas de entrega de obras de Red Fija.
- **Control de Contratistas y Habilitación de Personal:** Verificación de que las empresas colaboradoras cuenten con profesionales formalmente inscritos y acreditados para la recepción de obras.
- **Gobernanza de Accesos y Privilegios:** Monitoreo preventivo para revocar oportunamente atribuciones de firma digital a usuarios inactivos o desvinculados de la empresa colaboradora.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte de Usuarios de Firma (Happy Path)
* **Dado que** un Gestor de Obra o Administrador cuenta con sesión activa y Permiso de Seguridad `28` asignado,
* **Y existen** usuarios con roles de firma activos asignados a subproyectos de Red Fija en el sistema,
* **Cuando** el usuario pulsa sobre la opción de descarga correspondiente al endpoint `/generar_excelUsuarioFirma`,
* **Entonces** el sistema consulta la base de datos y genera el archivo plano con exactamente las 4 columnas canónicas (`NOMBRE`, `ROL`, `SUBPROYECTO`, `EECC`),
* **Y el archivo** se descarga en el navegador con el nombre `usuario_firma.csv` conteniendo los registros delimitados por tabulaciones (`\t`) y ordenados alfabéticamente por subproyecto.

#### Escenario 2: Notificación Operativa ante Inexistencia de Usuarios Asignados
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen usuarios activos vinculados a subproyectos para firma de actas,
* **Entonces** el sistema genera el archivo conteniendo únicamente la cabecera canónica de 4 columnas o notifica la ausencia de datos,
* **Y no se genera** ninguna interrupción no controlada en el terminal del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** un operador sin sesión activa o credenciales vencidas intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
