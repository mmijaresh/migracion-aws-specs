# Especificación Funcional: HU-MAS-095

## Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)

---

## 1. Propósito y Valor de Negocio

### 1.1 Declaración de Valor
* **Como:** Gestor Móvil Telefónica / Analista GETEC (Finanzas) / Supervisor de Finanzas.
* **Quiero:** Acceder a una consola centralizadora protegida por el permiso padre de base de datos `451` que articule y enrute de forma interactiva y segura hacia los 3 submódulos operacionales de Órdenes de Compra en modalidad Grupal (Bandeja Regular de Consulta, Bandeja de Quiebres y Atención Masiva de Solicitudes Batch SAP), habilitando condicionalmente cada opción según los privilegios RBAC asignados.
* **Para:** Contar con un punto de entrada único, intuitivo y estandarizado que organice el ciclo de vida de las bolsas de compra en Más Despliegue, garantizando que cada perfil (Gestor de Obra o Analista Financiero) acceda exclusivamente a las funciones autorizadas sin dispersión de enlaces ni fallos de seguridad.

### 1.2 Justificación Operativa
La modalidad de Orden de Compra Grupal (Bolsa de Compras) agrupa múltiples obras de Planta Interna y Despliegue Móvil que comparten contrata y contrato marco bajo un único contenedor presupuestario ante SAP ERP. Debido a la multiplicidad de actividades (consulta regular, auditoría de déficits presupuestales en quiebres y liquidación batch masiva con Fast-Track), este Hub actúa como la fachada operacional que orquesta la navegación integral de los usuarios.

---

## 2. Alcance y Actores

### 2.1 Actores y Roles Involucrados
* **Gestor Móvil Telefónica:**
  * Supervisa el avance general de obras y bolsas en la Bandeja Regular.
  * Acceso por defecto: Bandeja Regular (`HU-MAS-088`) y Atención Masiva (`HU-MAS-085`).
* **Analista GETEC (Finanzas):**
  * Audita y gestiona presupuestos, imputaciones contables y resolución de quiebres.
  * Acceso por defecto: Bandeja Regular (`HU-MAS-088`), Bandeja de Quiebres (`HU-MAS-092`) y Atención Masiva (`HU-MAS-085`).
* **Supervisor de Finanzas / Administrador:**
  * Control total sobre la totalidad de submódulos operativos y consolas resolutivas.

### 2.2 Alcance Funcional
* **Dentro del Alcance:**
  * Validación preventiva de sesión activa y posesión del permiso padre DB `451` (Scope `mas_despliegue:solicitud_oc_grupal:hub:read`).
  * Despliegue visual del Dashboard Hub con 3 tarjetas operativas de submódulos.
  * Evaluación reactiva de privilegios específicos por tarjeta para habilitar o atenuar el acceso.
  * Enrutamiento fluido contextual hacia cada consola especializada preservando el estado de autenticación.
  * Notificación clara ante intentos de acceso denegado o sesión expirada.
* **Fuera del Alcance:**
  * Consultas masivas de grillas de solicitudes (delegadas a la Bandeja Regular o de Quiebres).
  * Procesamiento batch de archivos Excel de liquidación SAP (delegado a la Atención Masiva).

---

## 3. Flujo Funcional de Trabajo (Paso a Paso)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario selecciona 'Orden De Compra IP Grupal'"]) --> ValidaSesion{"¿Sesión Activa?"}
    ValidaSesion -- "No" --> MsgSesion["Notifica Expiración de Sesión (MSG-MAS-OCG-001)"]
    MsgSesion --> RedirLogin["Redirige a Pantalla de Login"]
    
    ValidaSesion -- "Sí" --> ValidaPermisoPadre{"¿Posee Permiso Padre DB 451?<br>(hub:read)"}
    ValidaPermisoPadre -- "No" --> MsgDenegado["Notifica Acceso Denegado (MSG-MAS-OCG-017)"]
    MsgDenegado --> RedirInicio["Redirige a Página de Inicio"]
    
    ValidaPermisoPadre -- "Sí" --> CargaHub["1. Carga Dashboard Hub (pnlHubOcGrupal)"]
    CargaHub --> EvalPrivilegios["2. Evalúa Privilegios RBAC por Tarjeta Operativa"]
    
    EvalPrivilegios --> CardRegular["Tarjeta 1: Bandeja de Orden de Compra Grupal<br>(Permiso DB 452)"]
    EvalPrivilegios --> CardQuiebres["Tarjeta 2: Bandeja de Quiebres Presupuestales<br>(Permiso DB 453)"]
    EvalPrivilegios --> CardMasiva["Tarjeta 3: Atención Masiva de Solicitudes<br>(Permiso DB 451/452)"]
    
    CardRegular --> ClickRegular{"¿Usuario pulsa 'Acceder'?"}
    ClickRegular -- "Sí" --> NavRegular["Enruta a /bandeja-oc-grupal (HU-MAS-088)"]
    
    CardQuiebres --> ValidaPrivQuiebre{"¿Posee Permiso DB 453?"}
    ValidaPrivQuiebre -- "No" --> CardQuiebreDisabled["Tarjeta atenuada con badge 'Solo Finanzas'<br>Botón de acceso deshabilitado"]
    ValidaPrivQuiebre -- "Sí" --> NavQuiebres["Enruta a /bandeja-quiebres-oc-grupal (HU-MAS-092)"]
    
    CardMasiva --> ClickMasiva{"¿Usuario pulsa 'Acceder'?"}
    ClickMasiva -- "Sí" --> NavMasiva["Enruta a /atencion-masiva-oc-grupal (HU-MAS-085)"]
    
    NavRegular --> Fin(["🔴 Fin: Usuario en Consola Especializada"])
    NavQuiebres --> Fin
    NavMasiva --> Fin

    classDef proceso fill:#1e293b,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc;
    classDef decision fill:#0f172a,stroke:#f59e0b,stroke-width:1.5px,color:#f8fafc;
    classDef inicioFin fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5;
    classDef error fill:#4c0519,stroke:#f43f5e,stroke-width:1.5px,color:#ffe4e6;

    class CargaHub,EvalPrivilegios,CardRegular,CardQuiebres,CardMasiva,CardQuiebreDisabled,NavRegular,NavQuiebres,NavMasiva proceso;
    class ValidaSesion,ValidaPermisoPadre,ClickRegular,ValidaPrivQuiebre,ClickMasiva decision;
    class Inicio,Fin inicioFin;
    class MsgSesion,RedirLogin,MsgDenegado,RedirInicio error;
```

### 3.1 Descripción de Etapas Operativas
1. **Paso 1: Solicitud de Acceso al Módulo:** El usuario autenticado selecciona la opción "Módulo Administrativo -> Orden De Compra IP Grupal" desde la barra de navegación principal.
2. **Paso 2: Guardia de Seguridad Macro (Permiso DB 451):** El sistema intercepta la navegación y comprueba que el usuario retenga el permiso macro `451`. Si carece del permiso, se aborta la navegación con el mensaje oficial `MSG-MAS-OCG-017`.
3. **Paso 3: Renderizado del Hub Dashboard:** La consola despliega el contenedor `pnlHubOcGrupal` con título institucional, descripción contextual y tres tarjetas de acceso modular.
4. **Paso 4: Evaluación de Permisos por Tarjeta:** Cada tarjeta valida condicionalmente los privilegios del perfil:
   * **Bandeja Regular:** Habilitada para perfiles operativos y financieros (Permiso DB 452).
   * **Bandeja de Quiebres:** Exclusiva para perfiles financieros de GETEC y Supervisión (Permiso DB 453). Si el usuario es Gestor Móvil, se muestra atenuada con badge `"Solo Finanzas"`.
   * **Atención Masiva:** Habilitada para perfiles con privilegios de carga batch SAP (Permiso DB 451/452).
5. **Paso 5: Enrutamiento Contextual:** Al hacer clic en el botón de la tarjeta habilitada, el enrutador transiciona de inmediato hacia la consola especializada elegida.

---

## 4. Matriz de Controles e Interfaz de Usuario

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Disparador | Comportamiento y Validación |
| :--- | :--- | :---: | :--- | :--- |
| `pnlHubOcGrupal` | Panel Contenedor Principal | **Sí** | Contenedor maestro del Dashboard Hub de OC Grupal. | Grilla modular responsive (3 columnas en escritorio, 1 en dispositivos móviles). |
| `lblTituloHub` | Etiqueta Título Principal | **Sí** | Encabezado principal de la consola de navegación. | Muestra: `"Hub de Orden De Compra IP Grupal (Bolsa de Compras)"`. |
| `lblDescripcionHub` | Etiqueta Descriptiva | **Sí** | Texto descriptivo de la funcionalidad macro. | Presenta síntesis de consolidación de obras bajo modalidad bolsa. |
| `crdBandejaRegular` | Tarjeta Operativa 1 | **Sí** | Representa el submódulo de Consulta y Seguimiento Regular. | Borde contextual azul; interacción hover; expone título, descripción y badge de acceso. |
| `lblTituloBandejaRegular` | Etiqueta Título | **Sí** | Título del submódulo regular. | Muestra: `"Bandeja de Orden de Compra Grupal"`. |
| `lblDescBandejaRegular` | Etiqueta Descriptiva | **Sí** | Describe las capacidades del submódulo 1. | Muestra: `"Monitoreo multicriterio de solicitudes regulares, auditoría de obras hijas y desvío a quiebres."` |
| `bdgPermisoRegular` | Badge de Privilegio | **Sí** | Indica el estado de autorización del usuario. | Muestra `"Acceso Habilitado"` o `"Sin Permiso"`. |
| `btnAccederBandejaRegular` | Botón de Acción | **Sí** | Dispara navegación hacia la Bandeja Regular. | Enruta hacia `/mas-despliegue/administrativo/bandeja-oc-grupal`; deshabilitado si no posee permiso. |
| `crdBandejaQuiebres` | Tarjeta Operativa 2 | **Sí** | Representa el submódulo de Quiebres Presupuestales. | Borde contextual ámbar; expone título, descripción y badge de acceso. |
| `lblTituloBandejaQuiebres` | Etiqueta Título | **Sí** | Título del submódulo de quiebres. | Muestra: `"Bandeja de Quiebres Presupuestales"`. |
| `lblDescBandejaQuiebres` | Etiqueta Descriptiva | **Sí** | Describe las capacidades del submódulo 2. | Muestra: `"Evaluación técnica de bolsas en déficit presupuestal y dictamen de liberación transaccional por GETEC."` |
| `bdgPermisoQuiebres` | Badge de Privilegio | **Sí** | Indica el estado de autorización del usuario. | Muestra `"Acceso Habilitado"` o `"Solo Finanzas"`. |
| `btnAccederBandejaQuiebres` | Botón de Acción | **Sí** | Dispara navegación hacia la Bandeja de Quiebres. | Enruta hacia `/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal`; deshabilitado si no posee rol GETEC. |
| `crdAtencionMasiva` | Tarjeta Operativa 3 | **Sí** | Representa el submódulo de Atención Masiva Batch. | Borde contextual púrpura; expone título, descripción y badge de acceso. |
| `lblTituloAtencionMasiva` | Etiqueta Título | **Sí** | Título del submódulo de atención masiva. | Muestra: `"Atención Masiva de Solicitudes (Batch SAP)"`. |
| `lblDescAtencionMasiva` | Etiqueta Descriptiva | **Sí** | Describe las capacidades del submódulo 3. | Muestra: `"Carga de archivos Excel para creación, edición o anulación de OC y orquestación Fast-Track hacia EN OBRA."` |
| `bdgPermisoAtencionMasiva` | Badge de Privilegio | **Sí** | Indica el estado de autorización del usuario. | Muestra `"Acceso Habilitado"` o `"Sin Permiso"`. |
| `btnAccederAtencionMasiva` | Botón de Acción | **Sí** | Dispara navegación hacia la Atención Masiva. | Enruta hacia `/mas-despliegue/administrativo/atencion-masiva-oc-grupal`; deshabilitado si no posee permiso. |
| `spnCargaHub` | Spinner de Progreso | No | Señalizador visual durante verificación de roles. | Spinner centrado visible durante la resolución asíncrona de permisos. |
| `tstNotificacionHub` | Componente Notificación Toast | No | Alerta de permisos insuficientes o sesión caducada. | Mensajes emergentes con tiempo de permanencia de 4000ms. |

---

## 5. Reglas de Negocio Oficiales

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** El Hub orquesta el acceso hacia consolas que gobiernan la separación estricta entre financiamiento CAPEX (asociado a elementos PEP 2) y OPEX (asociado a cuentas contables y centros de costo CECO).
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal):** Todas las consolas accesibles desde el Hub operan bajo el principio de agrupación jerárquica, consolidando obras hijas bajo una bolsa matriz única.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** Facilita la navegación hacia consolas que calculan y monitorean techos presupuestarios globales por subproyecto y contrato marco.
* **`RN-MAS-020` (Transición de Estado Condicional de Itemplan Bolsa):** Conecta de forma transparente con los flujos que promueven el estado de la bolsa y sus obras dependientes.
* **`RN-MAS-021` (Fast-Track y Asignación Directa de OC Bolsa a Obras Hijas):** La tarjeta de Atención Masiva centraliza el disparador batch de SAP que, al liquidar la bolsa, hereda de inmediato la OC a las obras hijas y las pasa a `EN OBRA`.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal y Contrato Marco):** Verifica preventivamente que las opciones de gestión contractual correspondan a acuerdos marco vigentes.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera):** Las consolas articuladas aplican márgenes de tolerancia financiera estandarizados.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Circuitos Masivos):** Segrega físicamente en tarjetas distintas la operación de quiebres de la operación regular para evitar interferencias transaccionales.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados y Trazabilidad Inmutable):** Toda navegación entre módulos conserva el rastro de auditoría de acceso del operador.
* **`RN-GLO-002` (Autenticación y Rol Activo RBAC/JWT):** Exige autenticación activa y pertenencia al grupo de seguridad con permiso padre `451`.

---

## 6. Catálogo de Mensajes del Sistema

| Código Oficial | Tipo | Texto Oficial | Condición de Activación |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-OCG-001` | Error / Bloqueo | "Su sesión ha expirado, ingrese nuevamente." | Detección de token de sesión caducado o inválido al ingresar al Hub. |
| `MSG-MAS-OCG-002` | Advertencia | "Acceso denegado: no cuenta con privilegios para la Bandeja de Orden de Compra Grupal." | Intento de navegación hacia la Bandeja Regular sin permiso DB 452. |
| `MSG-MAS-OCG-003` | Advertencia | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal." | Intento de navegación hacia la Bandeja de Quiebres sin permiso DB 453. |
| `MSG-MAS-OCG-017` | Error / Bloqueo | "Acceso denegado: no cuenta con privilegios para acceder al Hub de Orden De Compra IP Grupal." | Intento de acceso a la consola Hub sin el permiso padre DB 451. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-MAS-095 @smoke @happy_path
Escenario: Acceso y visualización exitosa del Hub de Orden de Compra Grupal con privilegios completos
  Dado que el usuario autenticado cuenta con el permiso padre "451" (scope "mas_despliegue:solicitud_oc_grupal:hub:read")
  Y posee los privilegios complementarios para Bandeja Regular, Quiebres y Atención Masiva
  Cuando navega hacia la ruta "/mas-despliegue/administrativo/oc-grupal-hub"
  Entonces el sistema renderiza el Dashboard Hub "pnlHubOcGrupal"
  Y despliega habilitadas las 3 tarjetas operativas: "Bandeja de Orden de Compra Grupal", "Bandeja de Quiebres Presupuestales" y "Atención Masiva de Solicitudes (Batch SAP)"
  Y cada tarjeta muestra el badge "Acceso Habilitado" y su respectivo botón de navegación interactivo

@HU-MAS-095 @positive @navigation
Escenario: Navegación contextual hacia la Bandeja Regular
  Dado que el usuario visualiza el Hub de OC Grupal
  Cuando hace clic en el botón "btnAccederBandejaRegular"
  Entonces el sistema realiza la transición inmediata hacia "/mas-despliegue/administrativo/bandeja-oc-grupal"
  Y preserva el contexto de autenticación y permisos

@HU-MAS-095 @alternative @partial_permissions
Escenario: Visualización con permisos parciales (Gestor de Obra sin privilegios de Quiebres)
  Dado que un Gestor Móvil cuenta con el permiso padre "451" pero carece del permiso de Quiebres "453"
  Cuando accede al Hub de navegación
  Entonces el sistema despliega habilitadas las tarjetas de "Bandeja Regular" y "Atención Masiva"
  Y renderiza la tarjeta de "Bandeja de Quiebres" en estilo atenuado con el badge "Solo Finanzas"
  Y mantiene deshabilitado el botón "btnAccederBandejaQuiebres" impidiendo el acceso a dicha consola

@HU-MAS-095 @negative @security
Escenario: Bloqueo de acceso por carecer del permiso padre del módulo
  Dado que un usuario autenticado no posee el permiso padre "451"
  Cuando intenta acceder directamente a la URL del Hub
  Entonces el guardia de seguridad intercepta la petición
  Y deniega el acceso desplegando la notificación oficial "MSG-MAS-OCG-017"
  Y redirige al usuario a la página de inicio
```

---

## 8. Casos Extremos y Manejo de Errores

* **Pérdida de conectividad durante la navegación:** Si el usuario pierde conexión mientras se evalúan los permisos, el componente muestra un mensaje informativo en toast indicando fallo de red y permite reintentar la conexión.
* **Token JWT revocado en vuelo:** Si el token expira mientras el usuario permanece en el Hub, cualquier clic en los botones de navegación disparará la redirección inmediata hacia la pantalla de autenticación con el mensaje `MSG-MAS-OCG-001`.
* **Dispositivos móviles o pantallas de baja resolución:** El panel `pnlHubOcGrupal` adapta fluidamente la disposición de las tarjetas a una sola columna vertical, preservando la legibilidad de textos y accesibilidad de los botones táctiles.

---

## 9. Trazabilidad e Impacto Operativo

| Historia de Usuario Relacionada | Tipo de Vínculo | Descripción de la Relación Operativa |
| :--- | :--- | :--- |
| [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) | Submódulo Destino | Consola de Consulta y Monitoreo de Solicitudes de Bolsa de Orden de Compra Grupal. |
| [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) | Submódulo Destino | Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal. |
| [`HU-MAS-085`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-085/HU-MAS-085.md) | Submódulo Destino | Consola de Atención Masiva y Creación Batch SAP de Órdenes de Compra Grupal. |

---

## 10. Glosario Funcional Específico

* **Hub de Navegación:** Tablero o consola centralizadora que agrupa y organiza los puntos de acceso a submódulos de un mismo dominio funcional, aplicando gobernanza de permisos y evitando la dispersión de rutas en el menú del sistema.
* **Permiso Padre (DB 451):** Privilegio estructural que concede autorización para visualizar e interactuar con el módulo macro de Orden De Compra IP Grupal en la arquitectura Plan Obra 2.1 / HubLean.
* **Permiso Hijo (DB 452 / 453):** Privilegios especializados que autorizan el acceso a consolas operativas específicas (Consulta Regular o Quiebres Financieros).
* **Tarjeta de Módulo (`mat-card`):** Contenedor gráfico que resume la identidad, alcance y estado de autorización de un submódulo, ofreciendo un botón directo de navegación.

